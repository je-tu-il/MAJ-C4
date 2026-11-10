# -*- coding: utf-8 -*-
"""Citroen C4 SMEG+ Firmware & Map Updater Engine"""
import hashlib

def verify_firmware_package(data_bytes, expected_md5):
    h = hashlib.md5(data_bytes).hexdigest()
    return {
        "checksum_computed": h,
        "expected": expected_md5,
        "is_valid": h.lower() == expected_md5.lower(),
        "smeg_format_valid": len(data_bytes) > 0
    }
