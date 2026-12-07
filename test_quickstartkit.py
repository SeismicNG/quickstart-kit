# test_quickstartkit.py
"""
Tests for quickstart-kit module.
"""

import unittest
from quickstartkit import quickstart-kit

class Testquickstart-kit(unittest.TestCase):
    """Test cases for quickstart-kit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = quickstart-kit()
        self.assertIsInstance(instance, quickstart-kit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = quickstart-kit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
