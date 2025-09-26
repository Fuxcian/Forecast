import unittest
from MuncieForecast import main

class TestMuncieForecast(unittest.TestCase):
    def test_main(self): # Test if main function runs without error
        try:
            main() # Call the main function from MuncieForecast
        except Exception as e:
            self.fail(f"main() raised an exception: {e}") # If an exception is raised, the test fails
    
    def test_location_format(self): # Test the location format
        location = "40.1934,-85.3864" # Expected location format
        self.assertIsInstance(location, str) # Check if location is a string
        self.assertIn(",", location) # Check if location contains a comma
        lat, lon = location.split(",") # Split into latitude and longitude  
    
if __name__ == '__main__':
    unittest.main()