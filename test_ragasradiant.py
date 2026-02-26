# test_ragasradiant.py
"""
Tests for RagasRadiant module.
"""

import unittest
from ragasradiant import RagasRadiant

class TestRagasRadiant(unittest.TestCase):
    """Test cases for RagasRadiant class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = RagasRadiant()
        self.assertIsInstance(instance, RagasRadiant)
        
    def test_run_method(self):
        """Test the run method."""
        instance = RagasRadiant()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
