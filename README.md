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

## Status

Not tested end to end yet. The endpoint is created but the Hugging Face token is not set, so the worker cannot download the model and no image has been generated from it yet. Once the token is set, run the test script to try it.

One note: the Docker image uses CUDA 12.1 and RunPod flagged that newer GPUs want CUDA 12.8 or higher, so that is something to watch if the build acts up.

## How to test it

```bash
export RUNPOD_API_KEY=your-runpod-api-key
export ENDPOINT_ID=a3ptum5psvld0i
python test_endpoint.py "a cat sitting on a rooftop at sunset"
```

That saves the image as `output.png`.

Endpoint: `https://api.runpod.ai/v2/a3ptum5psvld0i/runsync`
