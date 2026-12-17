# Smart Healthcare Claims Resolution Navigator (v2.0)

An interactive **fictional** healthcare operations portfolio prototype built with Python and Streamlit.

## Features
- Guided decision wizard with Next, Back, and Reset
- Answer-dependent research guidance and pause-on-uncertainty behavior
- Visual investigation workflow map and progress dashboard
- Searchable synthetic troubleshooting library
- Three scenarios: apparent coverage denial, potentially incorrect processing, and COB

## Deploy
The Streamlit Community Cloud entry point is `app.py`. Keep `requirements.txt` with `streamlit>=1.35,<2`. Commit the new `app.py` to the existing GitHub repository's `main` branch to trigger a redeploy.

## Safety and limitations
Educational demonstration only. Not official UMR policy or a production claims tool. Never enter PHI, real claims, member/provider identifiers, credentials, confidential data, or internal PSD text. No live systems are connected. The app cannot determine coverage, payer responsibility, or authorize corrections. Consult approved current PSDs for actual work.
