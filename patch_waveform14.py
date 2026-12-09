#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tracktion Waveform 14 - Topluluk Turkce Dil Paketi Yamalayici (Community Turkish Localization Patcher)
- Surum bagimsiz dinamik tarama (sabit offset kullanmaz)
- Orijinal Waveform 14.exe dosyasini otomatik yedekler (.orig.bak)
- --restore ile tek komutta orijinal haline doner
"""

import argparse
import os
import shutil
import struct
import sys
import xml.etree.ElementTree as ET

try:
    import winreg
except ImportError:
    winreg = None

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_LANG = os.path.join(SCRIPT_DIR, "Turkish.lang")
DEFAULT_EXE = r"C:\Program Files\Tracktion\Waveform 14\Waveform 14.exe"
SETTINGS_PATH = os.path.expandvars(r"%APPDATA%\Tracktion\Waveform\Waveform.settings")

TARGET_MARKER = b"language: Japanese\r\ncountries: jp"


def find_waveform_exe() -> str:
    if os.path.exists(DEFAULT_EXE):
        return DEFAULT_EXE
    if winreg is not None:
        reg_paths = [
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
            (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        ]
        for hive, subkey in reg_paths:
            try:
                with winreg.OpenKey(hive, subkey) as key:
                    for i in range(winreg.QueryInfoKey(key)[0]):
                        try:
                            with winreg.OpenKey(key, winreg.EnumKey(key, i)) as app:
                                name, _ = winreg.QueryValueEx(app, "DisplayName")
                                if "Waveform 14" in str(name):
                                    loc, _ = winreg.QueryValueEx(app, "InstallLocation")
                                    cand = os.path.join(str(loc), "Waveform 14.exe")
                                    if os.path.exists(cand):
                                        return cand
                        except OSError:
                            continue
            except OSError:
                continue
    return DEFAULT_EXE


def set_waveform_language(lang_name: str) -> None:
    if not os.path.exists(SETTINGS_PATH):
        print(f"[Bilgi] Waveform.settings bulunamadi (uygulama ilk acildiginda olusur): {SETTINGS_PATH}")
        return
    tree = ET.parse(SETTINGS_PATH)
    root = tree.getroot()
    found = False
    for v in root.findall("VALUE"):
        if v.get("name") == "language":
            v.set("val", lang_name)
            found = True
            break
    if not found:
        el = ET.SubElement(root, "VALUE")
        el.set("name", "language")
        el.set("val", lang_name)
    tree.write(SETTINGS_PATH, encoding="UTF-8", xml_declaration=True)
    print(f"[OK] Waveform.settings -> language='{lang_name}'")


def locate_japanese_slot(data: bytes):
    buf_off = data.find(TARGET_MARKER)
    if buf_off == -1:
        raise RuntimeError("Waveform 14.exe icinde 'Japanese' dil tamponu bulunamadi.")
    if data.find(TARGET_MARKER, buf_off + 1) != -1:
        raise RuntimeError("Birden fazla 'Japanese' dil tamponu bulundu, guvenlik icin durduruldu.")

    buf_end = data.find(b"\x00", buf_off)
    if buf_end == -1:
        raise RuntimeError("Dil tamponunun sonu bulunamadi.")
    orig_size = buf_end - buf_off

    # Find mov dword ptr [rdx], orig_size  (x86-64 opcode: C7 02 <uint32>)
    pattern = b"\xc7\x02" + struct.pack("<I", orig_size)
    hits = []
    pos = 0
    while True:
        idx = data.find(pattern, pos)
        if idx == -1:
            break
        hits.append(idx + 2)  # offset of uint32 immediate
        pos = idx + 1

    if len(hits) != 1:
        raise RuntimeError(f"Dil boyut sabiti ({orig_size}) tekil olarak bulunamadi (eslesme: {len(hits)}).")

    return buf_off, orig_size, hits[0]


def restore(exe_path: str) -> None:
    bak_path = exe_path + ".orig.bak"
    if not os.path.exists(bak_path):
        print(f"[HATA] Yedek dosya bulunamadi: {bak_path}")
        sys.exit(1)
    shutil.copy2(bak_path, exe_path)
    set_waveform_language("English")
    print(f"[OK] Orijinal Waveform 14.exe geri yuklendi: {exe_path}")


def install(exe_path: str, lang_path: str, check_only: bool = False) -> None:
    if not os.path.exists(exe_path):
        print(f"[HATA] Waveform 14.exe bulunamadi: {exe_path}")
        sys.exit(1)
    if not os.path.exists(lang_path):
        print(f"[HATA] Dil dosyasi bulunamadi: {lang_path}")
        sys.exit(1)

    tr_bytes = open(lang_path, "rb").read()
    if not tr_bytes.startswith(b"language: Turkish"):
        print("[HATA] Turkish.lang dosyasi 'language: Turkish' basligi ile baslamiyor!")
        sys.exit(1)

    bak_path = exe_path + ".orig.bak"
    src_exe = bak_path if os.path.exists(bak_path) else exe_path
    raw = open(src_exe, "rb").read()

    buf_off, orig_size, size_off = locate_japanese_slot(raw)
    print(f"[OK] Dinamik tarama basarili:")
    print(f"     Kaynak EXE : {src_exe}")
    print(f"     Tampon     : 0x{buf_off:x} ({orig_size:,} bayt)")
    print(f"     Boyut addr : 0x{size_off:x}")
    print(f"     Turkish    : {len(tr_bytes):,} bayt (bos alan: {orig_size - len(tr_bytes):,} bayt)")

    if len(tr_bytes) > orig_size:
        print(f"[HATA] Turkish.lang ({len(tr_bytes)}) mevcut tampondan ({orig_size}) buyuk!")
        sys.exit(1)

    if check_only:
        print("[OK] --check modu tamamlandi, hicbir dosya degistirilmedi.")
        return

    if not os.path.exists(bak_path):
        print(f"[OK] Orijinal yedek aliniyor: {bak_path}")
        shutil.copy2(exe_path, bak_path)

    data = bytearray(raw)
    data[buf_off : buf_off + orig_size] = tr_bytes + b"\x00" * (orig_size - len(tr_bytes))
    struct.pack_into("<I", data, size_off, len(tr_bytes))

    tmp_exe = exe_path + ".tr_tmp"
    with open(tmp_exe, "wb") as f:
        f.write(data)
    os.replace(tmp_exe, exe_path)

    set_waveform_language("Turkish")
    print("[BASARILI] Waveform 14 Turkce dil paketi kuruldu!")


def disable_quick_edit() -> None:
    """Windows CMD ekranina yanlislikla tiklaninca donmayi (QuickEdit) engeller."""
    if os.name != "nt":
        return
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        h = k32.GetStdHandle(-10)  # STD_INPUT_HANDLE
        mode = ctypes.c_uint32()
        if k32.GetConsoleMode(h, ctypes.byref(mode)):
            # Clear ENABLE_QUICK_EDIT_MODE (0x0040), set ENABLE_EXTENDED_FLAGS (0x0080)
            k32.SetConsoleMode(h, (mode.value & ~0x0040) | 0x0080)
    except Exception:
        pass


def main():
    disable_quick_edit()
    parser = argparse.ArgumentParser(description="Tracktion Waveform 14 Turkce Dil Paketi")
    parser.add_argument("--exe", default=None, help="Waveform 14.exe yolu (varsayilan: otomatik bulunur)")
    parser.add_argument("--lang", default=DEFAULT_LANG, help="Turkish.lang dosya yolu")
    parser.add_argument("--restore", action="store_true", help="Orijinal Waveform 14.exe dosyasini geri yukle")
    parser.add_argument("--check", action="store_true", help="Degisiklik yapmadan sadece uyumlulugu test et")
    args = parser.parse_args()

    exe_path = args.exe or find_waveform_exe()
    if args.restore:
        restore(exe_path)
    else:
        install(exe_path, args.lang, check_only=args.check)


if __name__ == "__main__":
    main()
