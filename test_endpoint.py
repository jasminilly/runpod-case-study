"""Send a prompt to the deployed RunPod endpoint and save the image.

Usage:
    export RUNPOD_API_KEY=your-runpod-api-key
    export ENDPOINT_ID=your-endpoint-id
    python test_endpoint.py "a cat sitting on a rooftop at sunset"
"""

import base64
import json
import os
import sys
import urllib.request

API_KEY = os.environ["RUNPOD_API_KEY"]
ENDPOINT_ID = os.environ["ENDPOINT_ID"]

prompt = sys.argv[1] if len(sys.argv) > 1 else "a cat sitting on a rooftop at sunset"

payload = json.dumps(
    {"input": {"prompt": prompt, "num_inference_steps": 20}}
).encode("utf-8")

request = urllib.request.Request(
    f"https://api.runpod.ai/v2/{ENDPOINT_ID}/runsync",
    data=payload,
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    },
    method="POST",
)

with urllib.request.urlopen(request, timeout=600) as response:
    result = json.load(response)

image_base64 = result["output"]["image"]
with open("output.png", "wb") as f:
    f.write(base64.b64decode(image_base64))

print("Saved output.png")
