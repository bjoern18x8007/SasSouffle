# test_sassouffle.py
"""
Tests for SasSouffle module.
"""

import unittest
from sassouffle import SasSouffle

class TestSasSouffle(unittest.TestCase):
    """Test cases for SasSouffle class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SasSouffle()
        self.assertIsInstance(instance, SasSouffle)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SasSouffle()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
