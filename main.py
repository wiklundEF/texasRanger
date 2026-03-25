import requests
import json
import os

# 1. Fetch the Chuck Norris fact
url = "https://api.chucknorris.io/jokes/random?category=dev"
response = requests.get(url)

if response.status_code == 200:
    fact = response.json().get("value")
else:
    fact = "Chuck Norris doesn't have errors, the server just got scared."

# 2. Prepare the payload for Slack
# We use an environment variable for the webhook URL for security
slack_webhook_url = os.environ.get("SLACK_WEBHOOK_URL") 

slack_data = {
    "text": f"🥋 *Daily Chuck Norris Fact:*\n> {fact}"
}

# 3. Post to Slack
if slack_webhook_url:
    slack_response = requests.post(
        slack_webhook_url, 
        data=json.dumps(slack_data),
        headers={'Content-Type': 'application/json'}
    )
    
    if slack_response.status_code == 200:
        print("Fact delivered successfully!")
    else:
        print(f"Failed to post to Slack: {slack_response.status_code}, {slack_response.text}")
else:
    print("Error: SLACK_WEBHOOK_URL environment variable is not set.")
