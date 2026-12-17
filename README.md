# Healthcare Claims Resolution Navigator

A **hybrid Streamlit portfolio prototype** featuring a guided investigation wizard, cross-system progress dashboard, and searchable fictional research guidance.

## Scenarios
- Denied claim despite apparent coverage
- Potentially incorrect claim processing
- Coordination of Benefits (COB)

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Boundaries
This is a public educational demonstration, **not official UMR policy or a production claims tool**. System names are illustrative navigation labels based on the project brief. No UMR documents, internal URLs, member data, PHI, or credentials are included. Do not enter real case information. The prototype does not connect to any UMR system, decide coverage or payer responsibility, or authorize corrections. Consult current approved Performance Support Documents (PSDs) for actual work.

## Suggested next iterations
1. Add branching based on research findings, with mandatory PSD checkpoints.
2. Add a fictional system-navigation screenshot library.
3. Add a versioned, synthetic workflow catalog and unit tests.
4. Evaluate an internal deployment only after organizational approval and security review.
