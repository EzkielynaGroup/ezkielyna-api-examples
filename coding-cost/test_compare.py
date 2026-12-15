import json
import unittest
from decimal import Decimal as D
from pathlib import Path
from compare import estimate, prices


class Costs(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name('2026-12-15.json').read_text(), parse_float=D)
        self.rate = list(prices(self.data))[-1][2]

    def test_cache(self):
        for share, expected in [(0,'.15'),(50,'.0765'),(80,'.0324'),(90,'.0177'),(100,'.003')]:
            self.assertEqual(estimate(self.rate,1000000,share*10000,0,1), D(expected))

    def test_repeated(self):
        self.assertEqual(estimate(self.rate,10000,5000,2000,50), D('.09825'))

    def test_bad_inputs(self):
        for args in [(1,2,0,1),(1,-1,0,1),(1,0,-1,1),(1,0,0,0)]:
            with self.assertRaises(ValueError):
                estimate(self.rate,*args)

    def test_unknown(self):
        self.data['models'][-1]['prices']['default']['cached_input']=None
        with self.assertRaises(ValueError):
            list(prices(self.data))
