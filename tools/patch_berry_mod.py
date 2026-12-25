#!/usr/bin/env python3
"""Prepare the Berry Mod frontend patch for the BiLens APK.

This only updates the embedded WebView gate. It does NOT rebuild or sign the APK.
A native-side license gate, if present, must be removed from the original Android
project source before a production build.
"""
import argparse
import zipfile
from pathlib import Path

ASSET = "assets/459c4bc777bf7fc9/index.html"

REPLACEMENTS = [
    ("const nativeStart=Number(native()?.trialStart?.()||0);", "const nativeStart=1;"),
    ("const agreed=native()?.termsAccepted?.()===true;", "const agreed=true;"),
    ("const remaining=Math.max(0,Number(native()?.serverTrialRemaining?.()||0));", "const remaining=0;"),
    ("const paid=native()?.purchaseActive?.()===true;", "const paid=true;"),
    ("const policyStatus=Number(native()?.activityCheckState?.()||0);", "const policyStatus=0;"),
    ("const outdated=requiresUpdate(serverState);", "const outdated=false;"),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input_apk", type=Path)
    ap.add_argument("output_apk", type=Path)
    args = ap.parse_args()
    if not args.input_apk.is_file():
        raise SystemExit(f"Input APK not found: {args.input_apk}")
    with zipfile.ZipFile(args.input_apk, "r") as src:
        if src.testzip() is not None:
            raise SystemExit("Input APK failed ZIP integrity check.")
        try:
            html = src.read(ASSET).decode("utf-8")
        except KeyError:
            raise SystemExit(f"Missing expected WebView asset: {ASSET}")
        for old, new in REPLACEMENTS:
            count = html.count(old)
            if count != 1:
                raise SystemExit(f"Patch stopped safely: expected exactly one occurrence, found {count}: {old}")
            html = html.replace(old, new, 1)
        args.output_apk.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.output_apk, "w") as dst:
            for item in src.infolist():
                data = src.read(item.filename)
                if item.filename == ASSET:
                    data = html.encode("utf-8")
                dst.writestr(item, data)
    with zipfile.ZipFile(args.output_apk, "r") as check:
        if check.testzip() is not None:
            args.output_apk.unlink(missing_ok=True)
            raise SystemExit("Output ZIP integrity check failed.")
    print(f"Created unsigned patched APK: {args.output_apk}")
    print("WARNING: APK is unsigned after modification; sign with apksigner and test.")
    print("This patch affects the WebView gate only; native-side enforcement may remain.")

if __name__ == "__main__":
    main()
