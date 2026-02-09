#!/bin/bash
# Gemini Quota Watcher Script
# Checks Gemini API usage and sends alert if high

# Get today's usage count
COUNT=$(journalctl --since "today" | grep "provider=google-gemini-cli" | wc -l)

# Send alert if count exceeds threshold
if [ "$COUNT" -gt 800 ]; then
    # Send Telegram message using message tool
    MESSAGE="⚠️ Gemini Quota Alert: Used ${COUNT}/1000 requests today."
    echo "$MESSAGE"
    # The message will be sent by the cron job that runs this script
fi

exit 0