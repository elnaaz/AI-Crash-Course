#!/bin/bash
# Quick run script for the job search agent
# This is what gets called by cron daily

# Navigate to the script directory
cd "$(dirname "$0")/startup_job_agent"

# Load environment variables if .env exists
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Run the agent
python3 main.py
