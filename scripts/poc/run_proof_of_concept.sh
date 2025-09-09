#!/bin/bash
#
# Proof of Concept Test Runner
# ============================
#
# Executes the complete automated video creation proof of concept.
# This script provides a simple interface for testing the video creation pipeline.
#
# Author: Claude AI
# Project: AI Content Creation - Proof of Concept
# Date: 2025-09-09
#
# Usage: ./run_proof_of_concept.sh [scenario] [output_path]
#

set -e  # Exit on error

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
POC_SCRIPT="$PROJECT_ROOT/src/proof_of_concept/video_creator_poc.py"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging function
log() {
    echo -e "${BLUE}[$(date '+%Y-%m-%d %H:%M:%S')]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1" >&2
}

success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Function to check prerequisites
check_prerequisites() {
    log "🔍 Checking prerequisites..."
    
    local missing_deps=0
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        error "Python 3 is required but not installed"
        missing_deps=1
    else
        success "✅ Python 3 found: $(python3 --version)"
    fi
    
    # Check osascript (should be available on macOS)
    if ! command -v osascript &> /dev/null; then
        error "osascript is required but not found (macOS only)"
        missing_deps=1
    else
        success "✅ osascript available"
    fi
    
    # Check if we're on macOS
    if [[ "$OSTYPE" != "darwin"* ]]; then
        warning "⚠️ This tool is designed for macOS. Some features may not work on other platforms."
    else
        success "✅ Running on macOS"
    fi
    
    # Check QuickTime Player
    if ! osascript -e 'tell application "System Events" to exists application process "QuickTime Player"' 2>/dev/null; then
        if ! ls /Applications/QuickTime\ Player.app &> /dev/null; then
            error "QuickTime Player is required but not found"
            missing_deps=1
        else
            success "✅ QuickTime Player found"
        fi
    else
        success "✅ QuickTime Player available"
    fi
    
    # Check Safari
    if ! ls /Applications/Safari.app &> /dev/null; then
        error "Safari is required but not found"
        missing_deps=1
    else
        success "✅ Safari found"
    fi
    
    if [ $missing_deps -eq 1 ]; then
        error "❌ Prerequisites check failed. Please install missing dependencies."
        exit 1
    fi
    
    success "✅ All prerequisites satisfied"
}

# Function to display usage
show_usage() {
    cat << EOF
🎬 AI Content Creation - Proof of Concept Test Runner

USAGE:
    $0 [scenario] [output_path]

SCENARIOS:
    single_processing    - Demonstrate single invoice AI processing (default)
    batch_processing     - Demonstrate batch invoice processing

OUTPUT:
    output_path          - Optional custom output path for video file
                          (default: auto-generated with timestamp)

EXAMPLES:
    $0                              # Run with default scenario
    $0 single_processing            # Specify scenario
    $0 single_processing ./my_video.mov  # Custom output path

REQUIREMENTS:
    - macOS (for QuickTime Player and AppleScript)
    - Python 3
    - Safari browser
    - Internet connection for Odoo staging access

EOF
}

# Function to prepare environment
prepare_environment() {
    log "🔧 Preparing environment for proof of concept..."
    
    # Create output directories
    mkdir -p "$PROJECT_ROOT/examples/poc_output"
    
    # Make Python script executable
    chmod +x "$POC_SCRIPT"
    
    # Make component scripts executable
    chmod +x "$PROJECT_ROOT/src/proof_of_concept/odoo_setup/demo_data_setup.py"
    chmod +x "$PROJECT_ROOT/src/proof_of_concept/screen_recording/recording_controller.applescript"
    
    success "✅ Environment prepared"
}

# Function to run the proof of concept
run_poc() {
    local scenario="${1:-single_processing}"
    local output_path="$2"
    
    log "🚀 Starting Proof of Concept execution..."
    log "📋 Scenario: $scenario"
    
    if [ -n "$output_path" ]; then
        log "💾 Output: $output_path"
    else
        log "💾 Output: Auto-generated"
    fi
    
    echo
    echo "=" * 60
    
    # Build command
    local cmd="python3 \"$POC_SCRIPT\" \"$scenario\""
    if [ -n "$output_path" ]; then
        cmd="$cmd \"$output_path\""
    fi
    
    # Execute proof of concept
    if eval "$cmd"; then
        echo
        success "🎉 Proof of concept completed successfully!"
        
        # Show output location
        local output_dir="$PROJECT_ROOT/examples/poc_output"
        if [ -d "$output_dir" ]; then
            log "📁 Output files location: $output_dir"
            log "📄 Generated files:"
            ls -la "$output_dir" 2>/dev/null || true
        fi
        
        return 0
    else
        echo
        error "❌ Proof of concept failed!"
        return 1
    fi
}

# Function to show post-execution information
show_post_info() {
    cat << EOF

🎯 WHAT'S NEXT?

✅ If the proof of concept was successful, you now have:
   📹 A recorded video demonstrating AI Invoice Processing
   📊 Execution logs and metadata
   📋 Summary report with technical details

🔍 TO REVIEW RESULTS:
   1. Check the generated video file
   2. Review execution logs in examples/poc_output/poc_execution.log
   3. Examine the summary report: poc_summary_report.json

🚀 TO EXTEND THE SYSTEM:
   1. Modify browser automation for different workflows
   2. Add new scenarios to the demo data setup
   3. Enhance recording quality and post-processing
   4. Scale to other Ideawise modules

📚 FOR MORE INFORMATION:
   - Check docs/Video_Creation_Assessment.md
   - Review CLAUDE.md for project context
   - Examine individual component scripts for customization

EOF
}

# Main execution flow
main() {
    # Parse command line arguments
    if [[ "$1" == "-h" || "$1" == "--help" ]]; then
        show_usage
        exit 0
    fi
    
    local scenario="$1"
    local output_path="$2"
    
    # Display header
    echo
    echo "🎬 AI Content Creation - Proof of Concept"
    echo "=========================================="
    echo
    
    # Check prerequisites
    check_prerequisites
    
    echo
    
    # Prepare environment
    prepare_environment
    
    echo
    
    # Run proof of concept
    if run_poc "$scenario" "$output_path"; then
        show_post_info
        exit 0
    else
        error "Proof of concept execution failed"
        exit 1
    fi
}

# Execute main function with all arguments
main "$@"