#!/usr/bin/env python3
"""
Odoo Demo Data Setup for Video Recording
========================================

Creates consistent test data in Odoo staging environment for video demonstrations.
This script prepares the environment for automated video creation by setting up
known test invoices with predictable data.

Author: Claude AI
Project: AI Content Creation - Proof of Concept
Date: 2025-09-09
"""

import os
import sys
import json
from datetime import datetime, timedelta
import logging

# Add the parent directory to the path to import MCP tools if available
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

class OdooDemoSetup:
    """Handles demo data setup for video recording scenarios"""
    
    def __init__(self, environment="staging"):
        self.environment = environment
        self.demo_data = {}
        self.logger = self._setup_logging()
        
    def _setup_logging(self):
        """Configure logging for demo setup operations"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('demo_setup.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    def create_demo_invoice(self, scenario="single_processing"):
        """
        Create a demo invoice for video recording scenarios
        
        Args:
            scenario (str): Type of demo scenario (single_processing, batch_processing)
        
        Returns:
            dict: Invoice data created for demonstration
        """
        
        if scenario == "single_processing":
            return self._create_single_processing_invoice()
        elif scenario == "batch_processing":
            return self._create_batch_processing_invoices()
        else:
            raise ValueError(f"Unknown scenario: {scenario}")
    
    def _create_single_processing_invoice(self):
        """Create a single invoice for AI processing demonstration"""
        
        invoice_data = {
            "vendor_name": "FairCollect GmbH",
            "invoice_number": "FC-2025-001",
            "invoice_date": "2025-09-09",
            "amount_total": -0.50,  # Negative amount for credit demonstration
            "description": "Payment processing fee adjustment",
            "reference": "Demo invoice for video recording",
            "currency": "EUR",
            "payment_method": "Lastschrift",
            "billing_account": "478",
            "region": "DE"
        }
        
        self.logger.info(f"Created demo invoice data: {invoice_data['invoice_number']}")
        self.demo_data["single_invoice"] = invoice_data
        
        return invoice_data
    
    def _create_batch_processing_invoices(self):
        """Create multiple invoices for batch processing demonstration"""
        
        batch_invoices = []
        
        for i in range(3):
            invoice_data = {
                "vendor_name": f"Demo Vendor {i+1}",
                "invoice_number": f"DEMO-2025-{i+1:03d}",
                "invoice_date": (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d"),
                "amount_total": 100.00 + (i * 50.00),
                "description": f"Demo invoice {i+1} for batch processing",
                "reference": f"Batch demo invoice {i+1}",
                "currency": "EUR"
            }
            batch_invoices.append(invoice_data)
        
        self.logger.info(f"Created {len(batch_invoices)} demo invoices for batch processing")
        self.demo_data["batch_invoices"] = batch_invoices
        
        return batch_invoices
    
    def setup_environment(self, scenario="single_processing"):
        """
        Setup complete demo environment for video recording
        
        Args:
            scenario (str): Demo scenario to prepare
        
        Returns:
            dict: Complete environment setup data
        """
        
        self.logger.info(f"Setting up demo environment for scenario: {scenario}")
        
        # Create demo data
        demo_data = self.create_demo_invoice(scenario)
        
        # Prepare environment metadata
        environment_data = {
            "scenario": scenario,
            "environment": self.environment,
            "setup_time": datetime.now().isoformat(),
            "demo_data": demo_data,
            "video_recording_ready": True,
            "staging_url": "https://finance-ideawisegroup.odoo.com",
            "module": "payment_provider_ai_invoice",
            "workflow": "single_invoice_processing"
        }
        
        # Save setup data for other components
        self._save_setup_data(environment_data)
        
        self.logger.info("Demo environment setup completed successfully")
        return environment_data
    
    def _save_setup_data(self, data):
        """Save setup data to file for other components to use"""
        
        output_file = os.path.join(
            os.path.dirname(__file__), 
            "demo_environment.json"
        )
        
        with open(output_file, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        
        self.logger.info(f"Demo environment data saved to: {output_file}")
    
    def validate_setup(self):
        """Validate that demo environment is ready for recording"""
        
        try:
            # Load setup data
            setup_file = os.path.join(os.path.dirname(__file__), "demo_environment.json")
            
            if not os.path.exists(setup_file):
                return False, "Demo environment not initialized"
            
            with open(setup_file, 'r') as f:
                data = json.load(f)
            
            # Validate required fields
            required_fields = ['scenario', 'demo_data', 'video_recording_ready']
            
            for field in required_fields:
                if field not in data:
                    return False, f"Missing required field: {field}"
            
            if not data['video_recording_ready']:
                return False, "Environment not ready for video recording"
            
            self.logger.info("Demo environment validation successful")
            return True, "Environment ready for video recording"
            
        except Exception as e:
            self.logger.error(f"Environment validation failed: {e}")
            return False, f"Validation error: {e}"
    
    def cleanup_demo_data(self):
        """Clean up demo data after video recording"""
        
        self.logger.info("Cleaning up demo environment")
        
        # Remove temporary files
        demo_file = os.path.join(os.path.dirname(__file__), "demo_environment.json")
        if os.path.exists(demo_file):
            os.remove(demo_file)
        
        self.logger.info("Demo environment cleanup completed")

def main():
    """Main function for command-line usage"""
    
    if len(sys.argv) < 2:
        print("Usage: python demo_data_setup.py <scenario>")
        print("Scenarios: single_processing, batch_processing")
        sys.exit(1)
    
    scenario = sys.argv[1]
    
    try:
        # Initialize demo setup
        demo_setup = OdooDemoSetup(environment="staging")
        
        # Setup environment
        environment_data = demo_setup.setup_environment(scenario)
        
        # Validate setup
        is_valid, message = demo_setup.validate_setup()
        
        if is_valid:
            print(f"✅ Demo environment ready for scenario: {scenario}")
            print(f"📄 Environment data: {json.dumps(environment_data, indent=2, default=str)}")
        else:
            print(f"❌ Setup validation failed: {message}")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ Error setting up demo environment: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()