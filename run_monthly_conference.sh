#!/bin/bash
# Wrapper script for monthly conference research

# Navigate to the script directory
cd "$(dirname "$0")/startup_job_agent"

# Load environment variables if .env exists
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Run the monthly conference research
python3 monthly_conference_research.py
