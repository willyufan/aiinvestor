import unittest
from scripts.audit_executed_contributions import validate_run_scope


class ExecutedScopeTest(unittest.TestCase):
    def test_overlay_parent_is_not_missing_candidate(self):
        result = validate_run_scope(['a_overlay'], ['w'], {'a_overlay__w':{}, 'a__w':{}},
                                    lambda sid:sid.removesuffix('_overlay'))
        self.assertEqual(result, {'requested_windows':1, 'parent_windows':1})

    def test_parent_cannot_substitute_candidate(self):
        with self.assertRaises(ValueError):
            validate_run_scope(['a_overlay'], ['w'], {'a__w':{}}, lambda sid:'a')

    def test_unrelated_run_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_run_scope(['a'], ['w'], {'a__w':{}, 'b__w':{}})
