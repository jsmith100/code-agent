from setuptools import setup, find_packages

setup(
    name="code-agent",
    version="0.2.0",
    packages=find_packages(),
    install_requires=[
        "requests>=2.31.0",
    ],
    entry_points={
        "console_scripts": [
            "code-agent=code_agent.main:main",
        ],
    },
    python_requires=">=3.8",
    description="Offline AI assistant powered by Ollama with tool calling",
    author="Your Name",
    url="https://github.com/<your-username>/code-agent",
)
