import subprocess

def ask_copilot(prompt: str) -> str:
    """
    Ask GitHub Copilot a question via CLI and return the response.
    """
    result = subprocess.run(
        ["copilot", "-i", prompt],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())

    return result.stdout.strip()