"""
Test data management for Salesforce test automation framework.
"""
import os
import json
import pandas as pd
from typing import Dict, List, Any
from faker import Faker

class DataManager:
    """Manages test data for the automation framework."""
    
    def __init__(self):
        self.fake = Faker()
        self.test_data_dir = "test_data"
        os.makedirs(self.test_data_dir, exist_ok=True)
    
    def generate_account_data(self, count: int = 5) -> List[Dict[str, Any]]:
        """Generate test data for account creation."""
        account_data = []
        
        for _ in range(count):
            data = {
                "name": f"{self.fake.company()} {self.fake.random_int(min=1000, max=9999)}",
                "type": self.fake.random_element(elements=("Customer", "Prospect", "Partner", "Competitor")),
                "industry": self.fake.random_element(elements=(
                    "Technology", "Healthcare", "Finance", "Manufacturing", 
                    "Retail", "Education", "Government", "Non-Profit"
                )),
                "phone": self.fake.phone_number(),
                "website": f"https://www.{self.fake.domain_name()}"
            }
            account_data.append(data)
        
        return account_data
    
    def generate_contact_data(self, count: int = 5) -> List[Dict[str, Any]]:
        """Generate test data for contact creation."""
        contact_data = []
        
        for _ in range(count):
            data = {
                "first_name": self.fake.first_name(),
                "last_name": self.fake.last_name(),
                "email": self.fake.email(),
                "phone": self.fake.phone_number(),
                "account_name": f"{self.fake.company()} {self.fake.random_int(min=1000, max=9999)}",
                "title": self.fake.job(),
                "department": self.fake.random_element(elements=(
                    "Sales", "Marketing", "Engineering", "Support", 
                    "Finance", "HR", "Operations", "IT"
                ))
            }
            contact_data.append(data)
        
        return contact_data
    
    def get_login_credentials(self) -> List[Dict[str, str]]:
        """Get login credentials for testing."""
        return [
            {
                "username": os.getenv("SALESFORCE_USERNAME", "test@example.com"),
                "password": os.getenv("SALESFORCE_PASSWORD", "testpassword"),
                "description": "Valid credentials"
            },
            {
                "username": "invalid@example.com",
                "password": "invalidpassword",
                "description": "Invalid credentials"
            },
            {
                "username": "",
                "password": "testpassword",
                "description": "Empty username"
            },
            {
                "username": "test@example.com",
                "password": "",
                "description": "Empty password"
            }
        ]
    
    def get_experience_site_credentials(self) -> List[Dict[str, str]]:
        """Get experience site login credentials for testing."""
        return [
            {
                "username": os.getenv("EXPERIENCE_SITE_USERNAME", "contact@example.com"),
                "password": os.getenv("EXPERIENCE_SITE_PASSWORD", "contactpassword"),
                "description": "Valid contact credentials"
            },
            {
                "username": "invalid@example.com",
                "password": "invalidpassword",
                "description": "Invalid contact credentials"
            }
        ]
    
    def save_test_data_to_json(self, data: List[Dict], filename: str) -> None:
        """Save test data to JSON file."""
        filepath = os.path.join(self.test_data_dir, f"{filename}.json")
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_test_data_from_json(self, filename: str) -> List[Dict]:
        """Load test data from JSON file."""
        filepath = os.path.join(self.test_data_dir, f"{filename}.json")
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                return json.load(f)
        return []
    
    def save_test_data_to_excel(self, data: List[Dict], filename: str) -> None:
        """Save test data to Excel file."""
        filepath = os.path.join(self.test_data_dir, f"{filename}.xlsx")
        df = pd.DataFrame(data)
        df.to_excel(filepath, index=False)
    
    def load_test_data_from_excel(self, filename: str) -> List[Dict]:
        """Load test data from Excel file."""
        filepath = os.path.join(self.test_data_dir, f"{filename}.xlsx")
        if os.path.exists(filepath):
            df = pd.read_excel(filepath)
            return df.to_dict('records')
        return []
    
    def generate_all_test_data(self) -> None:
        """Generate all test data files."""
        # Generate and save account data
        account_data = self.generate_account_data(10)
        self.save_test_data_to_json(account_data, "accounts")
        self.save_test_data_to_excel(account_data, "accounts")
        
        # Generate and save contact data
        contact_data = self.generate_contact_data(10)
        self.save_test_data_to_json(contact_data, "contacts")
        self.save_test_data_to_excel(contact_data, "contacts")
        
        # Save login credentials
        login_credentials = self.get_login_credentials()
        self.save_test_data_to_json(login_credentials, "login_credentials")
        
        # Save experience site credentials
        experience_credentials = self.get_experience_site_credentials()
        self.save_test_data_to_json(experience_credentials, "experience_site_credentials")

# Global instance for easy access
test_data_manager = DataManager()
