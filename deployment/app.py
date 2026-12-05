"""UI Gradio untuk Chatbot FAQ Akademik Telkom University (dijalankan via Ollama)."""
import gradio as gr
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_FINETUNED = "chatbot-telu"
MODEL_BASE = "llama3.2:3b"  # untuk perbandingan sebelum fine-tuning: `ollama pull llama3.2:3b`


def tanya(model: str, pertanyaan: str) -> str:
    try:
        r = requests.post(
            OLLAMA_URL,
            json={"model": model, "messages": [{"role": "user", "content": pertanyaan}], "stream": False},
            timeout=120,
        )
        r.raise_for_status()
        return r.json()["message"]["content"]
    except Exception as e:  # tampilkan error di UI agar mudah di-debug
        return f"[Error] {e}"


def chat(pesan, riwayat):
    return tanya(MODEL_FINETUNED, pesan)


def bandingkan(pertanyaan):
    return tanya(MODEL_BASE, pertanyaan), tanya(MODEL_FINETUNED, pertanyaan)


with gr.Blocks(title="Chatbot FAQ Akademik Telkom University") as demo:
    gr.Markdown("# Chatbot FAQ Regulasi Akademik Telkom University")
    with gr.Tab("Chat"):
        gr.ChatInterface(chat)
    with gr.Tab("Sebelum vs Sesudah Fine-Tuning"):
        q = gr.Textbox(label="Pertanyaan")
        btn = gr.Button("Bandingkan")
        with gr.Row():
            out_base = gr.Textbox(label="Model dasar (Llama 3.2 3B)", lines=10)
            out_ft = gr.Textbox(label="Model fine-tuned", lines=10)
        btn.click(bandingkan, q, [out_base, out_ft])

if __name__ == "__main__":
    demo.launch()
