import base64
import os
from io import BytesIO

import runpod
import torch
from diffusers import FluxPipeline

# Load the model once when the worker starts. It stays in memory,
# so every request after the first one reuses it instead of reloading.
pipe = FluxPipeline.from_pretrained(
    "black-forest-labs/FLUX.1-dev",
    torch_dtype=torch.bfloat16,
    token=os.environ.get("HF_TOKEN"),
)
pipe.to("cuda")


def handler(event):
    # RunPod puts the request body under event["input"].
    job_input = event["input"]

    # The text prompt is the only required input.
    prompt = job_input.get("prompt", "a cat sitting on a rooftop at sunset")

    # Run the model. num_inference_steps controls quality vs speed,
    # guidance_scale controls how closely it follows the prompt.
    image = pipe(
        prompt,
        height=job_input.get("height", 1024),
        width=job_input.get("width", 1024),
        num_inference_steps=job_input.get("num_inference_steps", 20),
        guidance_scale=job_input.get("guidance_scale", 3.5),
    ).images[0]

    # The endpoint can only return JSON, so the image goes back
    # as a base64 string.
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    image_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return {"image": image_base64}


# Hand the handler to RunPod. RunPod calls handler() for each job
# that arrives at the endpoint.
runpod.serverless.start({"handler": handler})
