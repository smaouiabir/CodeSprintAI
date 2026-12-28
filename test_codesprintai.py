# test_codesprintai.py
"""
Tests for CodeSprintAI module.
"""

import unittest
from codesprintai import CodeSprintAI

class TestCodeSprintAI(unittest.TestCase):
    """Test cases for CodeSprintAI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CodeSprintAI()
        self.assertIsInstance(instance, CodeSprintAI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CodeSprintAI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
