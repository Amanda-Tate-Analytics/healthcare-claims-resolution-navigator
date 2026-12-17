import streamlit as st

st.set_page_config(page_title="Smart Claims Resolution Navigator", page_icon="🏥", layout="wide")
st.title("🏥 Smart Healthcare Claims Resolution Navigator")
st.caption("Version 2.0 | Fictional portfolio demonstration. Not an official UMR workflow or live system integration.")
st.warning("Never enter PHI, real claims, member/provider identifiers, internal PSD content, credentials, or confidential information. Follow current approved procedures for real work.")

WORKFLOWS = {
 "Denied claim despite apparent coverage": [
  ("CES", "Identify the fictional denial category and claim processing status.", "Is the denial reason understood?"),
  ("UMR Admin Portal", "Review fictional eligibility on the service date and relevant plan benefits.", "Is the benefit information sufficient to compare?"),
  ("CES", "Compare the fictional denial and claim attributes against the benefit information.", "Is a potential discrepancy identified?"),
  ("Knowledge Central", "Identify the governing PSD using an approved work environment. No PSD content is stored here.", "Have you identified and reviewed the applicable PSD?"),
  ("Authorized resolution path", "Follow only the PSD-approved research, referral, or correction process; use CARE / Claim Consult only if directed.", "Is the next authorized action clear?")],
 "Potentially incorrect claim processing": [
  ("CES", "Review fictional processing, payment, and adjustment history.", "Are the processing details clear?"),
  ("UMR Admin Portal", "Compare fictional coverage and plan benefits with the claim processing details.", "Is the comparison complete?"),
  ("Knowledge Central", "Locate and review the governing adjustment or escalation PSD.", "Have you identified and reviewed the applicable PSD?"),
  ("Authorized resolution path", "Use CARE / Claim Consult only if the PSD and your authorization permit it.", "Is the next authorized action clear?")],
 "Coordination of Benefits (COB)": [
  ("CES", "Review fictional other-insurance indicators and claim processing details.", "Is the available other-insurance information understood?"),
  ("UMR Admin Portal", "Review fictional eligibility and relevant coverage dates.", "Is the coverage-date research complete?"),
  ("Knowledge Central", "Locate and review the applicable COB PSD. Do not independently determine payer responsibility.", "Have you identified and reviewed the applicable PSD?"),
  ("Authorized resolution path", "Follow only the approved COB investigation, referral, or correction process.", "Is the next authorized action clear?")]
}

if "progress" not in st.session_state: st.session_state.progress = {}
if "position" not in st.session_state: st.session_state.position = {}
scenario=st.sidebar.selectbox("Choose a fictional scenario",list(WORKFLOWS))
steps=WORKFLOWS[scenario]
pos=st.session_state.position.get(scenario,0)
pos=max(0,min(pos,len(steps)-1))
answers=st.session_state.progress.setdefault(scenario,{})

def guidance(answer, stage):
    if answer == "Not reviewed": return "Begin by reviewing the fictional research objective."
    if answer == "Uncertain / needs review": return "Pause. Identify what is unclear and consult the governing PSD or an authorized support channel. Do not assume the next action."
    if answer == "No": return "Record the missing information and continue research only as the governing procedure permits. A claim correction is not authorized by this tool."
    if "PSD" in steps[stage][2]: return "PSD checkpoint acknowledged for this demonstration. Confirm the approved procedure and your authority before any real action."
    return "Finding recorded. Consider the next research stage if the approved PSD permits that sequence."

t1,t2,t3=st.tabs(["🧭 Guided decision wizard","🗺️ Workflow map & dashboard","🔎 Fictional research library"])
with t1:
    st.subheader(f"Step {pos+1} of {len(steps)}: {steps[pos][0]}")
    st.progress((pos+1)/len(steps))
    st.write(steps[pos][1])
    st.info(steps[pos][2])
    opts=["Not reviewed","Yes","No","Uncertain / needs review"]
    selected=st.radio("Your research finding",opts,index=opts.index(answers.get(pos,"Not reviewed")),key=f"answer_{scenario}_{pos}")
    answers[pos]=selected
    if selected == "Yes": st.success(guidance(selected,pos))
    elif selected in ("No","Uncertain / needs review"): st.warning(guidance(selected,pos))
    else: st.caption(guidance(selected,pos))
    if selected in ("No","Uncertain / needs review"):
        st.info("The next stage is not automatically recommended. Resolve uncertainty using approved guidance before proceeding.")
    c1,c2,c3=st.columns(3)
    with c1:
        if st.button("⬅ Back",disabled=pos==0): st.session_state.position[scenario]=pos-1; st.rerun()
    with c2:
        if st.button("Next ➡",disabled=pos==len(steps)-1 or selected!="Yes",type="primary"):
            st.session_state.position[scenario]=pos+1; st.rerun()
    with c3:
        if st.button("Reset scenario"):
            st.session_state.progress[scenario]={}; st.session_state.position[scenario]=0
            for j in range(len(steps)): st.session_state.pop(f"answer_{scenario}_{j}",None)
            st.rerun()
    st.caption("'Next' is a demonstration navigation control, not approval to proceed in a real claim workflow.")
with t2:
    st.subheader("Visual investigation pathway")
    lines=['digraph Workflow {','rankdir=LR;','node [shape=box style="rounded,filled" fillcolor="#E8F2FC" color="#4472A8" fontname="Arial"];']
    for j,(system,_,_) in enumerate(steps):
        label=f"{j+1}. {system}".replace('"','')
        fill="#D3F4DF" if answers.get(j)=="Yes" else ("#FFE4BD" if answers.get(j) in ("No","Uncertain / needs review") else "#E8F2FC")
        lines.append(f'n{j} [label="{label}" fillcolor="{fill}"];')
        if j: lines.append(f'n{j-1} -> n{j};')
    lines.append('}')
    st.graphviz_chart("\n".join(lines),use_container_width=True)
    completed=sum(answers.get(j)=="Yes" for j in range(len(steps)))
    st.progress(completed/len(steps),text=f"{completed} of {len(steps)} stages marked Yes")
    for j,(system,task,_) in enumerate(steps): st.write(f"**{j+1}. {system}** | {answers.get(j,'Not reviewed')}")
    st.caption("This diagram illustrates research stages only; actual PSD instructions may require a different sequence.")
with t3:
    st.subheader("Search synthetic troubleshooting topics")
    library={
      "Eligibility": "Review fictional coverage effective dates and the service date; compare with the relevant plan provisions.",
      "Benefit limitation": "Check fictional benefit limits, exclusions, and applicable conditions; apparent coverage does not guarantee payment.",
      "Duplicate claim": "Compare fictional claim history and service attributes; do not initiate an adjustment without authorization.",
      "Coordination of Benefits": "Review fictional other-insurance indicators and coverage dates; follow approved COB rules for payer responsibility.",
      "Authorization": "Research fictional authorization indicators and the applicable benefit requirements.",
      "Claim adjustment": "Review fictional processing history and the applicable PSD; use CARE / Claim Consult only if directed.",
      "PSD": "Locate current approved Performance Support Documents within the authorized work environment; do not copy internal content into this public app."}
    query=st.text_input("Search by topic",placeholder="Try COB, denial, benefit, adjustment, PSD")
    if query:
        found=[(k,v) for k,v in library.items() if query.casefold() in (k+' '+v).casefold()]
        if not found: st.info("No fictional entry matched. Use approved resources for actual work.")
        for title,body in found:
            with st.expander(title,expanded=True): st.write(body)
    else:
        st.write("Available fictional topics: " + ", ".join(library))
