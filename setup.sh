#!/bin/bash
# Setup script for scheduling the job search agent

set -e

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "========================================"
echo "Startup Job Search Agent - Setup"
echo "========================================"
echo ""

# Get the directory where the script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
AGENT_DIR="$SCRIPT_DIR/startup_job_agent"
MAIN_SCRIPT="$AGENT_DIR/main.py"

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is not installed${NC}"
    echo "Please install Python 3 and try again"
    exit 1
fi

echo -e "${GREEN}✓ Python 3 found${NC}"

# Install dependencies
echo ""
echo "Installing Python dependencies..."
cd "$AGENT_DIR"
pip3 install -r requirements.txt --quiet

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Dependencies installed${NC}"
else
    echo -e "${RED}✗ Failed to install dependencies${NC}"
    exit 1
fi

# Make main script executable
chmod +x "$MAIN_SCRIPT"
echo -e "${GREEN}✓ Made script executable${NC}"

# Setup environment variables
echo ""
echo "========================================"
echo "Email Configuration Setup"
echo "========================================"
echo ""
echo -e "${YELLOW}You need to configure email settings to send daily reports.${NC}"
echo ""
echo "For Gmail, you'll need:"
echo "  1. Your Gmail address"
echo "  2. An App Password (not your regular password)"
echo ""
echo "To create a Gmail App Password:"
echo "  1. Go to https://myaccount.google.com/apppasswords"
echo "  2. Select 'Mail' and 'Other (custom name)'"
echo "  3. Generate and copy the 16-character password"
echo ""

# Create .env file
ENV_FILE="$AGENT_DIR/.env"
if [ ! -f "$ENV_FILE" ]; then
    cat > "$ENV_FILE" << 'EOF'
# Email Configuration
SENDER_EMAIL=your-email@gmail.com
EMAIL_PASSWORD=your-app-password-here
RECIPIENT_EMAIL=Ellegentic@gmail.com

# SMTP Settings (Gmail by default)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Optional API Keys (for better startup data)
# Get Crunchbase API key from: https://data.crunchbase.com/docs
CRUNCHBASE_API_KEY=

# Optional: SerpAPI for web search (https://serpapi.com/)
SERP_API_KEY=
EOF
    echo -e "${GREEN}✓ Created .env template at $ENV_FILE${NC}"
    echo -e "${YELLOW}⚠ Please edit the .env file and add your credentials${NC}"
else
    echo -e "${YELLOW}⚠ .env file already exists${NC}"
fi

# Setup cron jobs
echo ""
echo "========================================"
echo "Cron Job Setup"
echo "========================================"
echo ""
echo "Would you like to schedule the agents? (y/n)"
echo "  - Daily job search at 6:00 AM"
echo "  - Monthly conference research on the 1st of each month"
read -r response

if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
    # Create wrapper script that loads environment variables
    WRAPPER_SCRIPT="$AGENT_DIR/run_agent.sh"
    cat > "$WRAPPER_SCRIPT" << EOF
#!/bin/bash
# Wrapper script to run the job search agent with environment variables

# Load environment variables
if [ -f "$ENV_FILE" ]; then
    export \$(cat "$ENV_FILE" | grep -v '^#' | xargs)
fi

# Run the Python script
cd "$AGENT_DIR"
python3 "$MAIN_SCRIPT" >> "$AGENT_DIR/logs/cron.log" 2>&1
EOF
    chmod +x "$WRAPPER_SCRIPT"
    
    # Create monthly conference wrapper
    MONTHLY_WRAPPER="$SCRIPT_DIR/run_monthly_conference.sh"
    cat > "$MONTHLY_WRAPPER" << EOF
#!/bin/bash
# Wrapper script for monthly conference research

# Load environment variables
if [ -f "$ENV_FILE" ]; then
    export \$(cat "$ENV_FILE" | grep -v '^#' | xargs)
fi

# Run the monthly conference research
cd "$AGENT_DIR"
python3 monthly_conference_research.py >> "$AGENT_DIR/logs/conference_cron.log" 2>&1
EOF
    chmod +x "$MONTHLY_WRAPPER"
    
    # Create logs directory
    mkdir -p "$AGENT_DIR/logs"
    
    # Add to crontab
    DAILY_JOB="0 6 * * * $WRAPPER_SCRIPT"
    MONTHLY_JOB="0 6 1 * * $MONTHLY_WRAPPER"
    
    # Check if cron jobs already exist
    CRON_EXISTS=false
    if crontab -l 2>/dev/null | grep -q "$WRAPPER_SCRIPT"; then
        echo -e "${YELLOW}⚠ Daily cron job already exists${NC}"
        CRON_EXISTS=true
    fi
    
    if crontab -l 2>/dev/null | grep -q "$MONTHLY_WRAPPER"; then
        echo -e "${YELLOW}⚠ Monthly cron job already exists${NC}"
        CRON_EXISTS=true
    fi
    
    if [ "$CRON_EXISTS" = false ]; then
        # Add new cron jobs
        (crontab -l 2>/dev/null; echo "$DAILY_JOB"; echo "$MONTHLY_JOB") | crontab -
        echo -e "${GREEN}✓ Cron jobs added successfully${NC}"
        echo "  Daily: Job search at 6:00 AM"
        echo "  Monthly: Conference research on 1st of month at 6:00 AM"
    fi
    
    echo ""
    echo "To view your cron jobs: crontab -l"
    echo "To edit your cron jobs: crontab -e"
    echo "Logs:"
    echo "  - Daily jobs: $AGENT_DIR/logs/cron.log"
    echo "  - Monthly conference: $AGENT_DIR/logs/conference_cron.log"
else
    echo "Skipping cron setup. You can run the agents manually:"
    echo "  Daily jobs: cd $AGENT_DIR && python3 main.py"
    echo "  Monthly conference: $SCRIPT_DIR/run_monthly_conference.sh"
fi

# Test run (optional)
echo ""
echo "========================================"
echo "Test Run"
echo "========================================"
echo ""
echo "Would you like to run a test now? (y/n)"
read -r test_response

if [[ "$test_response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
    echo ""
    echo "Running test..."
    echo ""
    
    # Load env vars if available
    if [ -f "$ENV_FILE" ]; then
        export $(cat "$ENV_FILE" | grep -v '^#' | xargs) 2>/dev/null || true
    fi
    
    python3 "$MAIN_SCRIPT"
else
    echo "Skipping test run."
fi

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo -e "${GREEN}Next steps:${NC}"
echo "  1. Edit $ENV_FILE and add your email credentials"
echo "  2. Run the agent manually to test: cd $AGENT_DIR && python3 main.py"
echo "  3. The agent will automatically run daily at 6:00 AM"
echo ""
echo -e "${YELLOW}Important:${NC}"
echo "  - Use a Gmail App Password, not your regular password"
echo "  - Make sure your system is running at 6:00 AM for the cron job"
echo "  - Check logs at: $AGENT_DIR/logs/cron.log"
echo ""
