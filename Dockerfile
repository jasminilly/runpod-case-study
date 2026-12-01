FROM runpod/pytorch:2.8.0-py3.11-cuda12.8.1-cudnn-devel-ubuntu22.04

WORKDIR /app

# The model is about 23GB and the worker disk is only 10GB, so the
# download has to go on the 100GB volume instead.
ENV HF_HOME=/runpod-volume/hf_cache

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY handler.py .

CMD ["python", "-u", "handler.py"]
