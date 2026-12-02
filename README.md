# RunPod Serverless Endpoint: FLUX.1-dev

I built a serverless endpoint on RunPod that takes a text prompt and returns a generated image. It runs FLUX.1-dev.

## What I built

- `handler.py` - the worker. It loads the model once when the worker starts, then takes a prompt from each request and returns the image as base64.
- `Dockerfile` - builds the image the worker runs on, with the handler and all the packages it needs.
- `requirements.txt` - runpod, diffusers, transformers, accelerate, safetensors.
- `test_endpoint.py` - sends a prompt to the endpoint and saves the image it returns as `output.png`.
- The endpoint itself on RunPod - `runpod-case-study`, one GPU worker, scales to zero when idle.

## How it works

You send a POST to the endpoint with a prompt. The worker runs the model on it and sends back a PNG as a base64 string. The test script decodes it and saves it.

The model loads once when the worker starts and stays in memory, so every request after the first one reuses it instead of reloading. That is the whole point of doing it this way instead of loading the model on every request.

You can also pass height, width, steps, and guidance scale with the prompt. Defaults are 1024x1024, 20 steps, 3.5 guidance.

## What I learned

- Serverless means you only pay while a worker is running. When nobody is using it, it scales to zero.
- Loading a big model is the slow part, so you do it once at startup, not per request.
- The endpoint can only return JSON, so the image has to go back as base64 and get decoded on the other end.
- FLUX.1-dev is a gated model. You have to accept the license on Hugging Face and set a token (HF_TOKEN) on the endpoint before it can download the model.

## What I fixed

- The first base image tag did not exist. The Dockerfile said runpod/pytorch:2.1.0-py3.10-cuda12.1.0, but that tag is not on Docker Hub, so the build failed twice. I changed it to 2.1.1-py3.10-cuda12.1.1, which exists, and the build went through.
- Then no worker would start. RunPod said the latest generation GPUs need a CUDA 12.8 or higher image, and mine was CUDA 12.1. I rebuilt on runpod/pytorch:2.8.0-py3.11-cuda12.8.1, and workers came online.
- Then the workers crashed loading the model. FLUX.1-dev is about 23GB and the worker disk is only 10GB, so the download ran out of space. I set HF_HOME to the 100GB volume the endpoint already has, so the model has room to download and stays cached there.
- Then the workers crashed with a GPU error on the split-up MIG cards RunPod gave me. I switched the endpoint to a specific RTX 4090 instead, and that error went away.
- Then the RTX 4090 ran out of memory. The model filled all 24GB and needed more. I switched to an RTX 6000 Ada with 48GB, and the model loaded fine.

## Status

Tested end to end. The endpoint generated a 1024x1024 image of a red bicycle from a text prompt in about 17 seconds. The model loads once when the worker starts and stays in memory, so requests after the first one are faster.

![A red bicycle generated from the prompt "a red bicycle"](output.png)

## How to test it

```bash
export RUNPOD_API_KEY=your-runpod-api-key
export ENDPOINT_ID=a3ptum5psvld0i
python test_endpoint.py "a cat sitting on a rooftop at sunset"
```

That saves the image as `output.png`.

Endpoint: `https://api.runpod.ai/v2/a3ptum5psvld0i/runsync`
