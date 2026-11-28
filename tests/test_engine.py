import unittest,itertools,random
from engine import answer
class BudgetTests(unittest.TestCase):
    def solve(self,rows,budget=4):
        return answer(rows,dict(facts=["power","water"],budget=budget))
    def test_global_choice(self):
        rows=[dict(id=i,text=t,claims=c) for i,t,c in [('a','one two three',{'power':'on'}),('b','two words',{'power':'on'}),('c','two words',{'water':'off'})]]
        self.assertEqual(self.solve(rows)['sources'],['b','c'])
    def test_conflict(self):
        rows=[dict(id=str(i),text='word',claims={'power':v}) for i,v in enumerate(['on','off'])]
        self.assertIn('power',self.solve(rows,1)['conflicts'])
    def test_empty(self): self.assertEqual(self.solve([],0)['missing'],['power','water'])
    def test_invalid(self):
        with self.assertRaises(ValueError): self.solve([],True)
    def test_exhaustive_reference(self):
        rng=random.Random(21)
        for _ in range(50):
            rows=[dict(id=str(i),text='x '*rng.randint(1,4),claims={k:'yes' for k in ['power','water'] if rng.randrange(2)}) for i in range(6)]
            b=rng.randrange(7)
            options=[]
            for n in range(7):
                for s in itertools.combinations(rows,n):
                    cost=sum(len(r['text'].split()) for r in s)
                    if cost<=b:options.append((-len({k for r in s for k in r['claims']}),cost,len(s),[r['id'] for r in s]))
            self.assertEqual(self.solve(rows,b)['sources'],min(options)[3])
