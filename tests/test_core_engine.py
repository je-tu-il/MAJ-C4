import unittest
from core_engine import verify_firmware_package

class TestC4(unittest.TestCase):
    def test_verify(self):
        b = b"SMEG_PLUS_UPDATE_V5.43"
        import hashlib
        m = hashlib.md5(b).hexdigest()
        res = verify_firmware_package(b, m)
        self.assertTrue(res["is_valid"])

if __name__ == "__main__":
    unittest.main()
