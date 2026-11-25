RunPod serverless endpoint case study. Deploy a serverless endpoint on RunPod running FLUX.1-dev. The endpoint takes a text prompt and returns a generated image.

Write a handler.py that handles serverless requests for the model. Build a Docker image with the handler and the model. Deploy a serverless endpoint on RunPod.

Test it by sending a text prompt and getting back a generated image.

Files: handler.py is the handler. Dockerfile builds the image. requirements.txt is the packages. test_endpoint.py sends a prompt to the endpoint and saves the image it returns.

FLUX.1-dev is gated, you have to accept the license on Hugging Face and set HF_TOKEN on the endpoint.
