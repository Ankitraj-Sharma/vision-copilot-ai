# Contributing to VisionCopilot AI

Thank you for contributing to **VisionCopilot AI — Real-Time Multimodal Edge Visual Assistant**!

## Getting Started

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/Ankitraj-Sharma/vision-copilot-ai.git
   cd vision-copilot-ai
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Launch the Streamlit application:
   ```bash
   streamlit run app.py
   ```

## Development & Test Guidelines

- Run all unit tests:
  ```bash
  python -m unittest discover -p "test_*.py"
  ```
- All localized vision heuristics and domain engines must maintain <25ms inference latency.
- Voice narration and recognition components must support zero-server client execution.
