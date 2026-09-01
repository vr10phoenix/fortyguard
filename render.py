import os
import time
import requests
import json

API_KEY = os.getenv("FORTYGUARD_API_KEY", "acaf16f3b31981938011e8f869bab1bb")
ACTIVITY_ID = "cd3c0156-ad04-48bd-854a-30d31a64a1e6"  # From your previous response

headers = {
    "api-key": API_KEY,
    "Content-Type": "application/json"
}

# Polling loop
status_url = f"https://api.fortyguard.com/v1/status/{ACTIVITY_ID}"

print(f"Polling activity {ACTIVITY_ID}...")
while True:
    res = requests.get(status_url, headers=headers, timeout=15)
    
    if res.status_code == 200:
        body = res.json()
        status = body.get("data", {}).get("status") or body.get("status")
        print(f"Current Status: {status}")
        
        if status == "Completed":
            result_data = body.get("data", {}).get("result", body.get("result", {}))
            
            # Save the result payload locally
            with open("heatmap_result.json", "w") as f:
                json.dump(result_data, f, indent=2)
            print("Heatmap generation finished! Saved to heatmap_result.json")
            break
        elif status in ["Failed", "Error"]:
            print("Job failed:", body)
            break
    else:
        print(f"Error {res.status_code}: {res.text}")
        break
        
    time.sleep(5)