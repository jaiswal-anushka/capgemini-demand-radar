"""A stand-in for GeminiJSON that returns canned, schema-shaped answers.

Used to test the Gemini code path (validation of model output, fallbacks,
faithfulness checks) without a network call or an API key."""


class FakeLLM:
    model = "fake-gemini"
    last_from_cache = False

    def __init__(self, answers: dict | None = None, fail: bool = False):
        self.answers = answers or {}
        self.fail = fail
        self.calls = []

    def generate(self, system, prompt, schema=None, **_):
        self.calls.append((system, prompt, schema))
        if self.fail:
            raise RuntimeError("429 RESOURCE_EXHAUSTED (simulated)")
        for key, ans in self.answers.items():
            if key in prompt:
                return ans
        return self.answers.get("*", {})
