from pathlib import Path
import os
import io
import gradio as gr
import replicate
import httpx
from PIL import Image
from dotenv import load_dotenv

MODEL = "orpatashnik/styleclip:7af9a66f36f97fee2fece7dcc927551a951f0022cbdd23747b9212f23fc17021"

def edit(image, target, strength, threshold):
    try:
        return run_edit(image, target, strength, threshold)
    except gr.Error:
        raise
    except Exception as exc:
        raise gr.Error(f"Editing failed ({type(exc).__name__}). Check API configuration and prediction history.") from exc

def run_edit(image, target, strength, threshold):
    if not image or not (target or "").strip():
        raise gr.Error("Upload a portrait and enter a target description.")
    # Use a file object for the hosted model, not a raw NumPy array.
    with open(image, "rb") as handle:
        output = replicate.run(os.getenv("REPLICATE_MODEL", MODEL), input={"input":handle, "target":target, "neutral":"a face", "manipulation_strength":strength, "disentanglement_threshold":threshold})
    if isinstance(output, (list, tuple)):
        if not output:
            raise RuntimeError("Model returned no files")
        output = output[0]
    if hasattr(output, "read"):
        data = output.read()
    else:
        response = httpx.get(str(output), timeout=120, follow_redirects=True)
        response.raise_for_status()
        data = response.content
    return Image.open(io.BytesIO(data)).convert("RGB")

if __name__ == '__main__':
    load_dotenv(Path(__file__).resolve().with_name(".env"))
    if not os.getenv("REPLICATE_API_TOKEN"):
        raise RuntimeError("Set REPLICATE_API_TOKEN in .env")
    gr.Interface(fn=edit, inputs=[gr.Image(type="filepath"), gr.Textbox(value="a face with blue eyes and blond hair", label="Target in English"), gr.Number(value=4.1, label="Manipulation strength"), gr.Number(value=.15, label="Disentanglement threshold")], outputs=gr.Image()).launch()
