
import json
import re
import time
import requests

from config import (
    OLLAMA_URL,
    OLLAMA_MODEL,
    OLLAMA_TIMEOUT,
    LLM_TEMPERATURE
)


class LLMService:

    def __init__(self):
        self.url = OLLAMA_URL
        self.model = OLLAMA_MODEL
        self.timeout = OLLAMA_TIMEOUT

    def health_check(self):
        try:
            tags_url = self.url.replace("/api/chat", "/api/tags")
            response = requests.get(tags_url, timeout=5)
            response.raise_for_status()

            models = response.json().get("models", [])
            available = [model.get("name", "") for model in models]

            model_loaded = any(
                name == self.model or name.startswith(self.model + ":")
                for name in available
            )

            return {
                "connected": True,
                "model": self.model,
                "model_available": model_loaded,
                "available_models": available
            }

        except requests.RequestException as error:
            return {
                "connected": False,
                "model": self.model,
                "model_available": False,
                "error": str(error)
            }

    def chat(self, messages, system=None, temperature=None, timeout=None):
        conversation = []

        if system:
            conversation.append({
                "role": "system",
                "content": system
            })

        conversation.extend(messages)

        payload = {
            "model": self.model,
            "messages": conversation,
            "stream": False,
            "options": {
                "temperature": (
                    temperature if temperature is not None
                    else LLM_TEMPERATURE
                ),
                "num_predict": 300,
                "num_ctx": 4096
            }
        }

        start_time = time.perf_counter()

        try:
            response = requests.post(
                self.url,
                json=payload,
                timeout=timeout or self.timeout
            )
            response.raise_for_status()

            content = response.json().get(
                "message", {}
            ).get("content", "").strip()

            if not content:
                raise ValueError("Ollama returned an empty response.")

            return {
                "ok": True,
                "content": content,
                "model": self.model,
                "duration_ms": round(
                    (time.perf_counter() - start_time) * 1000
                ),
                "error": None
            }

        except (
            requests.RequestException,
            ValueError,
            KeyError
        ) as error:
            return {
                "ok": False,
                "content": None,
                "model": self.model,
                "duration_ms": round(
                    (time.perf_counter() - start_time) * 1000
                ),
                "error": str(error)
            }

        
    def generate_json(self, messages, system=None, timeout=None):

        json_instruction = """
Return one valid JSON object only.
Do not use Markdown or code fences.
Do not write explanations outside JSON.
Follow the exact JSON structure requested by the user.
Keep the response short.
"""

        full_system = (system or "") + "\n" + json_instruction

        conversation = [
            {
                "role": "system",
                "content": full_system
            }
        ] + messages

        start_time = time.perf_counter()
        last_error = "Unknown JSON generation error"

        for attempt in range(2):

            payload = {
                "model": self.model,
                "messages": conversation,
                "format": "json",
                "stream": False,
                "options": {
                    "temperature": 0.1,
                    "num_predict": 300,
                    "num_ctx": 4096
                }
            }

            try:
                response = requests.post(
                    self.url,
                    json=payload,
                    timeout=timeout or self.timeout
                )

                response.raise_for_status()

                response_data = response.json()
                raw = response_data.get(
                    "message", {}
                ).get("content", "")

                raw = re.sub(
                    r"^```(?:json)?\s*|\s*```$",
                    "",
                    raw.strip(),
                    flags=re.IGNORECASE
                )

                if not raw:
                    last_error = (
                        "Ollama returned empty content. "
                        f"Response keys: {list(response_data.keys())}"
                    )
                    raise ValueError(last_error)

                result = json.loads(raw)

                if not isinstance(result, dict):
                    raise ValueError("Expected a JSON object.")

                return {
                    "ok": True,
                    "data": result,
                    "model": self.model,
                    "duration_ms": round(
                        (time.perf_counter() - start_time) * 1000
                    ),
                    "error": None
                }

            except json.JSONDecodeError as error:

                last_error = (
                    f"Invalid JSON: {error}. "
                    f"Raw response: {repr(raw[:300])}"
                )

                if attempt == 0:
                    conversation.append({
                        "role": "user",
                        "content": (
                            "Your previous response was invalid. "
                            "Return a valid JSON object only, "
                            "following the requested structure."
                        )
                    })

            except requests.RequestException as error:
                last_error = f"Ollama request failed: {error}"
                break

            except (ValueError, KeyError, TypeError) as error:
                last_error = str(error)

                if attempt == 0:
                    conversation.append({
                        "role": "user",
                        "content": (
                            "Return a non-empty, valid JSON object only."
                        )
                    })

        return {
            "ok": False,
            "data": None,
            "model": self.model,
            "duration_ms": round(
                (time.perf_counter() - start_time) * 1000
            ),
            "error": last_error
        }


llm_service = LLMService()
