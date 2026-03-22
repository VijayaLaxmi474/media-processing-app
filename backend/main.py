from fastapi import FastAPI
from pydantic import BaseModel
import requests
import subprocess
import os

app = FastAPI()

class RequestData(BaseModel):
    url: str
    operation: str

@app.post("/process")
def process_media(data: RequestData):
    try:
        input_file = "input.mp4"
        output_file = ""

        # Step 1: Download file
        r = requests.get(data.url)
        with open(input_file, "wb") as f:
            f.write(r.content)

        # Step 2: Process
        if data.operation == "thumbnail":
            output_file = "output.jpg"
            command = ["ffmpeg", "-i", input_file, "-ss", "00:00:02", "-vframes", "1", output_file]

        elif data.operation == "compress":
            output_file = "output.mp4"
            command = ["ffmpeg", "-i", input_file, "-vcodec", "libx264", "-crf", "28", output_file]

        elif data.operation == "audio":
            output_file = "output.mp3"
            command = ["ffmpeg", "-i", input_file, output_file]

        subprocess.run(command, timeout=30)

        return {"status": "success", "output": output_file}

    except Exception as e:
        return {"status": "error", "message": str(e)}
