#!/usr/bin/env python3
"""Scan an installed Bone Widget add-on and diff its UI strings against our zh-Hans dictionary.

Usage:
    python scripts/diff_strings.py
    python scripts/diff_strings.py --bone-widget "C:\\path\\to\\bone_widget"
    python scripts/diff_strings.py --mo "C:\\path\\to\\zh_HANS\\LC_MESSAGES\\blender.mo"
"""

import argparse
import ast
import collections
import inspect
import json
import os
import pathlib
import struct
import sys

UI_FUNCS = {
    "label", "operator", "prop", "menu", "popover", "prop_enum", "prop_menu_enum",
    "operator_menu_enum", "prop_search", "popup_menu", "invoke_props_dialog", "invoke_confirm",
}
PROPS = {
    "StringProperty", "BoolProperty", "IntProperty", "FloatProperty", "EnumProperty",
    "FloatVectorProperty", "IntVectorProperty", "BoolVectorProperty",
    "PointerProperty", "CollectionProperty",
}
TEXT_VARS = {"text", "label", "btn_text", "title", "message", "face_data_info"}


def _consts(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.IfExp):
        return _consts(node.body) + _consts(node.orelse)
    if isinstance(node, ast.JoinedStr) and all(isinstance(v, ast.Constant) for v in node.values):
        return ["".join(v.value for v in node.values)]
    return []


def _single_str(node):
    c = _consts(node)
    return c[0] if len(c) == 1 else None


def extract_strings(bw_root: pathlib.Path):
    """Return OrderedDict[msg, set[kind]] of translatable UI strings in Bone Widget."""
    out = collections.OrderedDict()

    def add(msg, kind):
        if isinstance(msg, str) and msg.strip():
            out.setdefault(msg, set()).add(kind)

    for py_file in sorted(bw_root.rglob("*.py")):
        tree = ast.parse(py_file.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                bases = {ast.unparse(b) for b in node.bases}
                is_ui = any(b.endswith(("Operator", "Panel", "Menu")) for b in bases) or any(
                    isinstance(st, ast.Assign)
                    and any(getattr(t, "id", "") in ("bl_idname", "bl_label") for t in st.targets)
                    for st in node.body
                )
                for st in node.body:
                    if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
                        if st.targets[0].id in ("bl_label", "bl_description"):
                            for v in _consts(st.value):
                                add(v, st.targets[0].id)
                doc_raw = ast.get_docstring(node, clean=False)
                if is_ui and doc_raw:
                    add(inspect.cleandoc(doc_raw), "docstring")
                    if doc_raw != inspect.cleandoc(doc_raw):
                        add(doc_raw, "docstring_raw")

            if isinstance(node, ast.Call):
                fn = node.func
                name = fn.attr if isinstance(fn, ast.Attribute) else (fn.id if isinstance(fn, ast.Name) else "")
                kws = {k.arg: k.value for k in node.keywords if k.arg}
                if name in UI_FUNCS:
                    for key in ("text", "title", "heading", "message", "confirm_text", "placeholder"):
                        if key in kws:
                            for v in _consts(kws[key]):
                                add(v, f"ui.{name}")
                    if name == "label" and node.args:
                        for v in _consts(node.args[0]):
                            add(v, "ui.label")
                if name == "draw_dropdown_header" and len(node.args) >= 4:
                    for v in _consts(node.args[3]):
                        add(v, "ui.prop")
                if name in PROPS:
                    for key in ("name", "description"):
                        if key in kws:
                            for v in _consts(kws[key]):
                                add(v, f"prop.{key}")
                    if "items" in kws and isinstance(kws["items"], (ast.List, ast.Tuple)):
                        for it in kws["items"].elts:
                            if isinstance(it, (ast.Tuple, ast.List)) and len(it.elts) >= 3:
                                for v in _consts(it.elts[1]):
                                    add(v, "enum.name")
                                for v in _consts(it.elts[2]):
                                    add(v, "enum.desc")
                if name == "report" and len(node.args) >= 2:
                    for v in _consts(node.args[1]):
                        add(v, "report")

            # Also pick up enum-item lists returned from helper functions (e.g. get_import_options)
            if isinstance(node, ast.Return) and isinstance(node.value, (ast.List, ast.Tuple)):
                elts = node.value.elts
                if elts and all(isinstance(e, (ast.Tuple, ast.List)) and len(e.elts) >= 3 for e in elts):
                    for e in elts:
                        ident = _single_str(e.elts[0])
                        label = _single_str(e.elts[1])
                        desc = _single_str(e.elts[2])
                        if ident and ident.isupper() and label is not None and desc is not None:
                            add(label, "enum.name")
                            add(desc, "enum.desc")

            if isinstance(node, ast.Assign) and len(node.targets) == 1:
                t = node.targets[0]
                tname = t.id if isinstance(t, ast.Name) else (t.attr if isinstance(t, ast.Attribute) else "")
                if tname in TEXT_VARS:
                    for v in _consts(node.value):
                        add(v, "var." + tname)
                if isinstance(node.value, (ast.List, ast.Tuple)):
                    elts = node.value.elts
                    if elts and all(isinstance(e, ast.Tuple) and len(e.elts) >= 2 for e in elts):
                        for e in elts:
                            a = _single_str(e.elts[0])
                            b = _single_str(e.elts[1])
                            if a and a.startswith("BONEWIDGET_PT") and b:
                                add(b, "panel.name")
                            elif len(e.elts) >= 3 and b and _single_str(e.elts[2]) is not None and a and a.isupper():
                                add(b, "enum.name")
                                add(_single_str(e.elts[2]), "enum.desc")
    return out


def read_mo(mo_path: pathlib.Path):
    data = mo_path.read_bytes()
    magic = struct.unpack("<I", data[:4])[0]
    endian = "<" if magic == 0x950412DE else ">"
    _, count, orig_off, trans_off = struct.unpack(endian + "4I", data[4:20])
    cat = {}
    for i in range(count):
        ol, oo = struct.unpack(endian + "2I", data[orig_off + 8 * i : orig_off + 8 * i + 8])
        tl, to = struct.unpack(endian + "2I", data[trans_off + 8 * i : trans_off + 8 * i + 8])
        k = data[oo : oo + ol].decode("utf-8", "replace")
        v = data[to : to + tl].decode("utf-8", "replace")
        ctx, msg = k.split("\x04", 1) if "\x04" in k else ("*", k)
        cat[(ctx, msg.split("\x00")[0])] = v.split("\x00")[0]
    return cat


def load_current_dict(init_path: pathlib.Path):
    tree = ast.parse(init_path.read_text(encoding="utf-8"))
    zh, op_only = {}, {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id == "ZH":
                zh = ast.literal_eval(node.value)
            elif node.targets[0].id == "OPERATOR_ONLY":
                op_only = ast.literal_eval(node.value)
    return zh, op_only


def autodetect_bone_widget():
    appdata = os.environ.get("APPDATA")
    if not appdata:
        return None
    base = pathlib.Path(appdata) / "Blender Foundation" / "Blender"
    if not base.exists():
        return None
    candidates = []
    for ver_dir in base.iterdir():
        bw = ver_dir / "extensions" / "blender_org" / "bone_widget"
        if bw.is_dir():
            candidates.append(bw)
    candidates.sort(key=lambda p: [int(x) if x.isdigit() else 0 for x in p.parts[-4].split(".")], reverse=True)
    return candidates[0] if candidates else None


def autodetect_mo():
    base = pathlib.Path(r"C:\Program Files\Blender Foundation")
    if not base.exists():
        return None
    mos = sorted(base.glob("Blender */*/datafiles/locale/zh_HANS/LC_MESSAGES/blender.mo"), reverse=True)
    return mos[0] if mos else None


def main():
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Diff Bone Widget strings against bone_widget_zh_hans.")
    parser.add_argument("--bone-widget", type=pathlib.Path, help="Path to installed bone_widget directory")
    parser.add_argument("--mo", type=pathlib.Path, help="Path to Blender zh_HANS blender.mo dictionary")
    args = parser.parse_args()

    bw_dir = args.bone_widget or autodetect_bone_widget()
    if not bw_dir or not bw_dir.is_dir():
        print("Could not find installed bone_widget folder. Pass --bone-widget <path>.", file=sys.stderr)
        sys.exit(1)

    mo_path = args.mo or autodetect_mo()
    official = read_mo(mo_path) if (mo_path and mo_path.is_file()) else {}

    extracted = extract_strings(bw_dir)
    zh, op_only = load_current_dict(repo_root / "bone_widget_zh_hans" / "__init__.py")

    missing = []
    official_covered = []
    for msg in extracted:
        if msg in zh or msg in op_only:
            continue
        if ("*", msg) in official or ("Operator", msg) in official:
            official_covered.append(msg)
        else:
            missing.append(msg)

    obsolete = [msg for msg in zh if msg not in extracted]

    manifest = bw_dir / "blender_manifest.toml"
    bw_ver = ""
    if manifest.is_file():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("version"):
                bw_ver = line.strip()
                break

    print(f"Bone Widget path : {bw_dir} ({bw_ver})")
    print(f"Official .mo     : {mo_path if mo_path else '(not found)'}")
    print(f"Extracted strings: {len(extracted)}")
    print(f"Current ZH dict  : {len(zh)} (+ {len(op_only)} operator-only)")
    print(f"Official covered : {len(official_covered)}")
    print(f"Missing (NEW)    : {len(missing)}")
    print(f"Obsolete (OLD)   : {len(obsolete)}")

    if missing:
        print("\n--- New untranslated strings (paste into ZH in bone_widget_zh_hans/__init__.py) ---")
        for m in missing:
            print(f"    {json.dumps(m, ensure_ascii=False)}: \"\",")

    if obsolete:
        print("\n--- Strings no longer found in Bone Widget (consider removing) ---")
        for m in obsolete:
            print(f"    {json.dumps(m, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
