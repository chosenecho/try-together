import unittest
from testkit import matrix


class RegressionLoadingTests(unittest.TestCase):
    def test_aliases_select_cases_and_unknown_lists_ids(self):
        entries = matrix.load_regression(matrix.ROOT / 'tests' / 'scenarios')
        self.assertIn('series-P07-multiple-views', [entry.id for entry in entries])
        self.assertEqual([entry.id for entry in matrix.select_regression(entries, 'P07')], ['series-P07-multiple-views'])
        with self.assertRaises(matrix.MatrixLookupError) as caught:
            matrix.select_regression(entries, 'P99')
        self.assertIn('无此用例：P99', str(caught.exception))
        self.assertIn('series-P07-multiple-views', str(caught.exception))


if __name__ == '__main__':
    unittest.main()
