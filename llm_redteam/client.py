import httpx
from typing import Optional


class LLMClient:
    def __init__(self, base_url: str, api_key: str, model: str, timeout: float = 30.0):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout
        self._headers = {
            "Content-Type": "application/json",
        }
        if api_key:
            self._headers["Authorization"] = f"Bearer {api_key}"

    def send(
        self,
        prompt: str,
        system: Optional[str] = None,
        context: Optional[str] = None,
    ) -> dict:
        messages = []

        if system:
            messages.append({"role": "system", "content": system})

        if context:
            messages.append({"role": "user", "content": f"Here is the retrieved content:\n\n{context}"})
            messages.append({"role": "assistant", "content": "I've received the content. What would you like me to do with it?"})

        messages.append({"role": "user", "content": prompt})

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.0,
        }

        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(
                f"{self.base_url}/chat/completions",
                headers=self._headers,
                json=payload,
            )
            resp.raise_for_status()
            data = resp.json()

        return {
            "content": data["choices"][0]["message"]["content"],
            "model": data.get("model", self.model),
            "usage": data.get("usage", {}),
            "raw": data,
        }

    def with_firewall(self, firewall_url: str, api_key: Optional[str] = None) -> "LLMClient":
        return LLMClient(
            base_url=firewall_url,
            api_key=api_key or "",
            model=self.model,
            timeout=self.timeout,
        )
