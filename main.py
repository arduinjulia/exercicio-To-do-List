import unittest
from test_todo import TestToDoList

loader = unittest.TestLoader()
suite = loader.loadTestsFromTestCase(TestToDoList)
runner = unittest.TextTestRunner(verbosity=2)
runner.run(suite)
