import json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class InterfaceTests(unittest.TestCase):
    def test_demo(self):
        with tempfile.TemporaryDirectory() as tmp:
            r=subprocess.run([sys.executable,ROOT/'app.py',ROOT/'example.json',ROOT/'query.json'],cwd=tmp,capture_output=True,text=True,check=True)
        result=json.loads(r.stdout)
        if ROOT.name=='ScheduleWitness':
            self.assertEqual(result['answer'],'11:00')
            self.assertEqual([r['id'] for r in result['evidence']],['A2'])
        else:
            self.assertEqual(result['sources'],['meter','valve'])
            self.assertEqual(result['answer']['water']['value'],'off')
    def test_missing_input(self):
        r=subprocess.run([sys.executable,ROOT/'app.py',ROOT/'absent.json',ROOT/'query.json'],capture_output=True)
        self.assertEqual(r.returncode,2)
        self.assertFalse(r.stdout)
