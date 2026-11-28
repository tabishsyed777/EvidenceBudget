import unittest
from engine import answer
class Repairs(unittest.TestCase):
    def lookup(self,fact,text='Power on.'):
        return answer([dict(id='x',text=text,claims={'power':'on'})],dict(facts=[fact],budget=5))
    def test_normalized(self): self.assertEqual(self.lookup(' Power ')['sources'],['x'])
    def test_unverified(self): self.assertEqual(self.lookup('power','Power off.')['answer']['power']['verification'],'unverified')
    def test_typo(self): self.assertEqual(self.lookup('pwer')['sources'],['x'])
    def test_synonym(self): self.assertEqual(self.lookup('electricity')['sources'],['x'])
