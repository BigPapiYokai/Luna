from llama_cpp import Llama

class LlamaInterface:
    def __init__(self, model_path, personality=""):
        self.llm = Llama(model_path=model_path, n_ctx=2048)
        self.personality = personality

    def generate_response(self, prompt, emotions=""):
        full_prompt = f"{self.personality}\n{emotions}\nUser: {prompt}\nAI:"
        output = self.llm(
            full_prompt,
            max_tokens=256,
            stop=["User:", "\nUser"],
            echo=False
        )
        return output["choices"][0]["text"].strip()
