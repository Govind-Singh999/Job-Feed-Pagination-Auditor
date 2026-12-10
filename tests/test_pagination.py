import unittest
from pagination import analyze

class UtilityTests(unittest.TestCase):
    def test_complete(self):
        result = analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 4, 'ids': ['job-1', 'job-2']}, {'offset': 2, 'total': 4, 'ids': ['job-3', 'job-4']}]})
        self.assertEqual({k: result[k] for k in ['complete', 'unique_records']}, {'complete': True, 'unique_records': 4})

    def test_missing(self):
        result = analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 4, 'ids': ['job-1', 'job-2']}]})
        self.assertEqual({k: result[k] for k in ['missing_page_count', 'complete']}, {'missing_page_count': 1, 'complete': False})

    def test_duplicate(self):
        result = analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 4, 'ids': ['job-1', 'job-2']}, {'offset': 2, 'total': 4, 'ids': ['job-2', 'job-4']}]})
        self.assertEqual({k: result[k] for k in ['duplicate_ids', 'complete']}, {'duplicate_ids': ['job-2'], 'complete': False})

    def test_changing_total(self):
        result = analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 4, 'ids': ['job-1', 'job-2']}, {'offset': 2, 'total': 3, 'ids': ['job-3']}]})
        self.assertEqual({k: result[k] for k in ['inconsistent_totals', 'complete']}, {'inconsistent_totals': True, 'complete': False})

    def test_empty(self):
        result = analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 0, 'ids': []}]})
        self.assertEqual({k: result[k] for k in ['complete']}, {'complete': True})

    def test_short_last(self):
        result = analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 3, 'ids': ['job-1', 'job-2']}, {'offset': 2, 'total': 3, 'ids': ['job-3']}]})
        self.assertEqual({k: result[k] for k in ['complete']}, {'complete': True})

    def test_short_page(self):
        result = analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 4, 'ids': ['job-1']}, {'offset': 2, 'total': 4, 'ids': ['job-3', 'job-4']}]})
        self.assertEqual({k: result[k] for k in ['page_length_mismatch_offsets', 'complete']}, {'page_length_mismatch_offsets': [0], 'complete': False})

    def test_duplicate_offset(self):
        with self.assertRaises(ValueError):
            analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 4, 'ids': []}, {'offset': 0, 'total': 4, 'ids': []}]})

    def test_offset(self):
        with self.assertRaises(ValueError):
            analyze({'page_size': 2, 'pages': [{'offset': 1, 'total': 4, 'ids': []}]})

    def test_boolean(self):
        with self.assertRaises(ValueError):
            analyze({'page_size': True, 'pages': [{'offset': 0, 'total': 4, 'ids': []}]})

    def test_bad_id(self):
        with self.assertRaises(ValueError):
            analyze({'page_size': 2, 'pages': [{'offset': 0, 'total': 4, 'ids': ['x']}]})

