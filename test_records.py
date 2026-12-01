import unittest
from read_input import read_input


class RecordsTest(unittest.TestCase):
    def test_scene_inputs(self):
        '键相不明且热动作恢复前已有振动变化，实际扣量重发。'
        _, r = read_input()
        self.assertEqual(r['events'][5],r['events'][-1])
        self.assertLess(r['events'][7]['tick']-r['events'][5]['tick'],r['rig']['settle'])
        self.assertNotEqual(r['events'][2]['rev'],r['events'][3]['rev'])
