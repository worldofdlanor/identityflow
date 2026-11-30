import unittest
from identity import Directory

class LifecycleTests(unittest.TestCase):
    def setUp(self):
        self.d=Directory()
        self.d.onboard("alice","analyst")
    def test_defaults(self):
        self.assertEqual(self.d.users["alice"].grants, {"reports.read"})
    def test_self_approval(self):
        k=self.d.request("alice","reports.export")
        with self.assertRaises(PermissionError): self.d.approve(k,"alice")
    def test_approval(self):
        self.d.approve(self.d.request("alice","reports.export"),"security-reviewer")
        self.assertIn("reports.export",self.d.users["alice"].grants)
    def test_transfer(self):
        self.d.transfer("alice","engineer")
        self.assertNotIn("reports.read",self.d.users["alice"].grants)
    def test_offboard(self):
        k=self.d.request("alice","reports.export")
        self.d.offboard("alice")
        self.assertFalse(self.d.users["alice"].grants)
        self.assertNotIn(k,self.d.pending)
