import hashlib
import unittest
from unittest.mock import patch, Mock
from tempfile import TemporaryDirectory
from pathlib import Path
from youdao_signing import truncate, make_sign
from document_translation import wait_until_complete, download_document

class Tests(unittest.TestCase):
    def test_truncation(self):
        self.assertEqual(truncate("abcdefghijklmnopqrst"), "abcdefghijklmnopqrst")
        self.assertEqual(truncate("abcdefghijklmnopqrstu"), "abcdefghij21lmnopqrstu")
    def test_sign(self):
        self.assertEqual(make_sign("key", "hello", "salt", "123", "secret"), hashlib.sha256(b"keyhellosalt123secret").hexdigest())
    @patch("document_translation.query_status", side_effect=[{"status":5},{"status":"4"}])
    def test_poll(self, _):
        self.assertEqual(wait_until_complete("task", interval=0)["status"], "4")
    @patch("document_translation.query_status", return_value={"status":"-3"})
    def test_failed_task(self, _):
        with self.assertRaises(RuntimeError):
            wait_until_complete("task")
    @patch("document_translation.common_auth", return_value={})
    @patch("document_translation.requests.post")
    def test_json_download(self, post, _):
        post.return_value = Mock(headers={"Content-Type":"application/json"}, json=lambda:{"errorCode":"0"})
        with TemporaryDirectory() as d:
            dest = Path(d)/"out.docx"
            with self.assertRaises(RuntimeError):
                download_document("task", str(dest))
            self.assertFalse(dest.exists())

if __name__ == "__main__":
    unittest.main()
