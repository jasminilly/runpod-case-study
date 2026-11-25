RunPod serverless endpoint for the case study. It takes a text prompt and returns a generated image with FLUX.1-dev.

handler.py is the handler. Dockerfile builds the image. requirements.txt is the packages. test_endpoint.py sends a prompt to the endpoint and saves the image it returns.

FLUX.1-dev is gated, you have to accept the license on Hugging Face and set HF_TOKEN on the endpoint.
