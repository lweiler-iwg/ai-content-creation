#!/usr/bin/env python3
"""
Video Creator Proof of Concept
=============================

Main orchestration script for automated video creation proof of concept.
Coordinates demo data setup, browser automation, and screen recording to
create a complete AI Invoice Processing demonstration video.

Author: Claude AI
Project: AI Content Creation - Proof of Concept  
Date: 2025-09-09

Usage: python video_creator_poc.py [scenario] [output_path]
"""

import os
import sys
import json
import subprocess
import time
import logging
from datetime import datetime
from pathlib import Path

class VideoCreatorPOC:
    """Main orchestrator for proof of concept video creation"""
    
    def __init__(self, scenario="single_processing", output_path=None):
        self.scenario = scenario
        self.output_path = output_path or self._generate_output_path()
        self.project_root = Path(__file__).parent.parent.parent.parent
        self.logger = self._setup_logging()
        self.components = self._initialize_components()
        
    def _setup_logging(self):
        """Configure logging for the orchestration process"""
        log_file = self.project_root / "examples" / "poc_output" / "poc_execution.log"
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    def _initialize_components(self):
        """Initialize paths to component scripts"""
        poc_root = self.project_root / "src" / "proof_of_concept"
        
        return {
            "demo_setup": poc_root / "odoo_setup" / "demo_data_setup.py",
            "browser_automation": poc_root / "browser_automation" / "invoice_processing_workflow.js",
            "recording_controller": poc_root / "screen_recording" / "recording_controller.applescript"
        }
    
    def _generate_output_path(self):
        """Generate output path with timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"AI_Invoice_Processing_POC_{timestamp}.mov"
        return self.project_root / "examples" / "poc_output" / filename
    
    def create_video(self):
        """Execute the complete video creation pipeline"""
        
        self.logger.info("🚀 Starting Video Creation Proof of Concept")
        self.logger.info(f"📋 Scenario: {self.scenario}")
        self.logger.info(f"💾 Output: {self.output_path}")
        
        try:
            # Phase 1: Environment Setup
            self.logger.info("📋 Phase 1: Setting up demo environment")
            demo_data = self._setup_demo_environment()
            
            # Phase 2: Recording Preparation  
            self.logger.info("🔧 Phase 2: Preparing recording environment")
            self._prepare_recording_environment()
            
            # Phase 3: Execute Video Creation
            self.logger.info("🎬 Phase 3: Executing video creation")
            video_result = self._execute_video_creation()
            
            # Phase 4: Post-Processing and Validation
            self.logger.info("✅ Phase 4: Validating and finalizing")
            validation_result = self._validate_and_finalize(video_result)
            
            self.logger.info("🎉 Video creation proof of concept completed successfully!")
            return {
                "success": True,
                "output_path": str(self.output_path),
                "scenario": self.scenario,
                "demo_data": demo_data,
                "validation": validation_result
            }
            
        except Exception as e:
            self.logger.error(f"❌ Video creation failed: {e}")
            return {
                "success": False,
                "error": str(e),
                "scenario": self.scenario
            }
    
    def _setup_demo_environment(self):
        """Setup Odoo demo environment for recording"""
        
        self.logger.info("🔧 Setting up demo data in Odoo")
        
        try:
            # Run demo data setup script
            cmd = [sys.executable, str(self.components["demo_setup"]), self.scenario]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                self.logger.info("✅ Demo environment setup completed")
                
                # Load the created demo environment data
                demo_file = self.components["demo_setup"].parent / "demo_environment.json"
                if demo_file.exists():
                    with open(demo_file, 'r') as f:
                        demo_data = json.load(f)
                    return demo_data
                else:
                    return {"status": "completed", "scenario": self.scenario}
            else:
                raise Exception(f"Demo setup failed: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            raise Exception("Demo environment setup timed out")
        except Exception as e:
            raise Exception(f"Failed to setup demo environment: {e}")
    
    def _prepare_recording_environment(self):
        """Prepare screen recording environment"""
        
        self.logger.info("📹 Preparing screen recording environment")
        
        try:
            # Run recording preparation
            cmd = ["osascript", str(self.components["recording_controller"]), "prepare"]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            
            if result.returncode == 0:
                self.logger.info("✅ Recording environment prepared")
                self.logger.info(f"📝 Preparation result: {result.stdout.strip()}")
            else:
                raise Exception(f"Recording preparation failed: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            raise Exception("Recording preparation timed out")
        except Exception as e:
            raise Exception(f"Failed to prepare recording environment: {e}")
    
    def _execute_video_creation(self):
        """Execute the coordinated video creation process"""
        
        self.logger.info("🎬 Starting coordinated video creation")
        
        try:
            # Step 1: Start screen recording
            self.logger.info("🔴 Starting screen recording")
            self._start_recording()
            
            # Step 2: Wait for recording to initialize
            self.logger.info("⏳ Waiting for recording initialization")
            time.sleep(3)
            
            # Step 3: Execute browser automation
            self.logger.info("🌐 Executing browser automation workflow")
            automation_result = self._execute_browser_automation()
            
            # Step 4: Wait for workflow completion
            self.logger.info("⏳ Waiting for workflow completion")
            time.sleep(5)
            
            # Step 5: Stop screen recording
            self.logger.info("⏹️ Stopping screen recording")
            recording_result = self._stop_recording()
            
            return {
                "recording_started": True,
                "automation_executed": automation_result,
                "recording_stopped": recording_result,
                "output_file": str(self.output_path)
            }
            
        except Exception as e:
            # Ensure recording is stopped even if there's an error
            try:
                self._stop_recording()
            except:
                pass
            raise e
    
    def _start_recording(self):
        """Start screen recording"""
        
        try:
            cmd = ["osascript", str(self.components["recording_controller"]), "start", str(self.output_path)]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
            
            if result.returncode == 0:
                self.logger.info("🎥 Screen recording started successfully")
                return True
            else:
                raise Exception(f"Failed to start recording: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            raise Exception("Recording start timed out")
    
    def _execute_browser_automation(self):
        """Execute browser automation workflow"""
        
        try:
            cmd = ["osascript", "-l", "JavaScript", str(self.components["browser_automation"])]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            
            if result.returncode == 0:
                self.logger.info("✅ Browser automation completed successfully")
                self.logger.info(f"📝 Automation result: {result.stdout.strip()}")
                return result.stdout.strip()
            else:
                self.logger.warning(f"⚠️ Browser automation warning: {result.stderr}")
                return result.stderr  # Continue even if there are warnings
                
        except subprocess.TimeoutExpired:
            raise Exception("Browser automation timed out")
    
    def _stop_recording(self):
        """Stop screen recording"""
        
        try:
            cmd = ["osascript", str(self.components["recording_controller"]), "stop", str(self.output_path)]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
            
            if result.returncode == 0:
                self.logger.info("🎬 Screen recording stopped successfully")
                return result.stdout.strip()
            else:
                self.logger.warning(f"⚠️ Recording stop warning: {result.stderr}")
                return result.stderr
                
        except subprocess.TimeoutExpired:
            raise Exception("Recording stop timed out")
    
    def _validate_and_finalize(self, video_result):
        """Validate video creation and finalize output"""
        
        self.logger.info("🔍 Validating video creation results")
        
        validation = {
            "output_file_exists": self.output_path.exists(),
            "file_size": 0,
            "creation_time": None,
            "validation_passed": False
        }
        
        try:
            if validation["output_file_exists"]:
                # Get file statistics
                stat = self.output_path.stat()
                validation["file_size"] = stat.st_size
                validation["creation_time"] = datetime.fromtimestamp(stat.st_ctime).isoformat()
                
                # Basic validation: file exists and has reasonable size
                if validation["file_size"] > 1024:  # At least 1KB
                    validation["validation_passed"] = True
                    self.logger.info(f"✅ Video file created successfully: {validation['file_size']} bytes")
                else:
                    self.logger.warning("⚠️ Video file is very small, may be incomplete")
            else:
                self.logger.warning("⚠️ Output video file not found")
            
            # Cleanup demo environment
            self._cleanup_demo_environment()
            
            # Generate summary report
            self._generate_summary_report(video_result, validation)
            
            return validation
            
        except Exception as e:
            self.logger.error(f"❌ Validation failed: {e}")
            validation["validation_error"] = str(e)
            return validation
    
    def _cleanup_demo_environment(self):
        """Clean up demo environment after recording"""
        
        try:
            # Run demo cleanup
            from odoo_setup.demo_data_setup import OdooDemoSetup
            demo_setup = OdooDemoSetup()
            demo_setup.cleanup_demo_data()
            
            # Run recording cleanup  
            cmd = ["osascript", str(self.components["recording_controller"]), "cleanup"]
            subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            
            self.logger.info("🧹 Environment cleanup completed")
            
        except Exception as e:
            self.logger.warning(f"⚠️ Cleanup warning: {e}")
    
    def _generate_summary_report(self, video_result, validation):
        """Generate a summary report of the proof of concept execution"""
        
        report = {
            "proof_of_concept": "AI Content Creation - Video Generation",
            "execution_time": datetime.now().isoformat(),
            "scenario": self.scenario,
            "output_path": str(self.output_path),
            "video_creation_result": video_result,
            "validation_result": validation,
            "components_used": {
                "demo_setup": str(self.components["demo_setup"]),
                "browser_automation": str(self.components["browser_automation"]),
                "recording_controller": str(self.components["recording_controller"])
            }
        }
        
        # Save report
        report_file = self.project_root / "examples" / "poc_output" / "poc_summary_report.json"
        report_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        self.logger.info(f"📊 Summary report generated: {report_file}")

def main():
    """Command-line interface for the proof of concept"""
    
    scenario = "single_processing"
    output_path = None
    
    if len(sys.argv) > 1:
        scenario = sys.argv[1]
    
    if len(sys.argv) > 2:
        output_path = Path(sys.argv[2])
    
    print("🎬 AI Content Creation - Video Generation Proof of Concept")
    print(f"📋 Scenario: {scenario}")
    print(f"💾 Output: {output_path or 'Auto-generated'}")
    print("=" * 60)
    
    try:
        # Create video creator instance
        creator = VideoCreatorPOC(scenario, output_path)
        
        # Execute proof of concept
        result = creator.create_video()
        
        # Display results
        if result["success"]:
            print("\n🎉 PROOF OF CONCEPT SUCCESSFUL!")
            print(f"📹 Video created: {result['output_path']}")
            print(f"📊 Scenario: {result['scenario']}")
            
            if "validation" in result:
                validation = result["validation"]
                print(f"✅ File exists: {validation['output_file_exists']}")
                print(f"📏 File size: {validation.get('file_size', 0)} bytes")
                print(f"🔍 Validation passed: {validation['validation_passed']}")
        else:
            print("\n❌ PROOF OF CONCEPT FAILED!")
            print(f"🐛 Error: {result['error']}")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n⚠️ Proof of concept interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()