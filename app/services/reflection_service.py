class ReflectionService:

    @staticmethod
    def should_retry(
        prompt: str,
        response: str,
    ) -> bool:

        if not response:
            return True

        response = response.strip().lower()

        bad_responses = [
            "",
            "i don't know",
            "i do not know",
            "unknown",
            "none",
            "null",
            "n/a",
        ]

        if response in bad_responses:
            return True

        if len(response) < 8:
            return True

        return False
