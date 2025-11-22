# Deployment notes (Vertex AI Agent Engine)
This file outlines steps to deploy to Vertex Agent Engine using ADK.
1. Ensure Google Cloud project with billing enabled.
2. Install and initialize Google Cloud SDK, enable Vertex AI APIs and Agent Engine.
3. Install ADK and follow ADK docs for packaging and deployment. See ADK docs: https://google.github.io/adk-docs/ and Vertex docs. citeturn0search14turn0search5

Minimal commands (illustrative):
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
# follow ADK packaging steps
adk deploy --target agent-engine --project YOUR_PROJECT_ID
```
See ADK docs for exact steps and permissions required.
