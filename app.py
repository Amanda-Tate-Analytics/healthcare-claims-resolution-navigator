import streamlit as st

st.set_page_config(page_title="Claims Resolution Navigator", page_icon="🏥", layout="wide")
st.title("🏥 Healthcare Claims Resolution Navigator")
st.caption("Portfolio demonstration only. Synthetic scenarios; not UMR guidance or a live-system integration.")
st.warning("Do not enter member, provider, claim, employee, or other confidential information. Always follow approved PSDs and authorization rules.")

WORKFLOWS = {
    "Denied claim despite apparent coverage": [
        ("CES", "Review the fictional denial category, claim status, and processing details.", "Is the denial reason understood?"),
        ("UMR Admin Portal", "Review the fictional service-date eligibility and relevant benefit category.", "Is the coverage information sufficient for comparison?"),
        ("CES", "Compare the fictional claim attributes against the benefit findings.", "Is a discrepancy still suspected?"),
        ("Knowledge Central", "Find and verify the applicable approved PSD in your authorized environment.", "Have you identified the governing procedure?"),
        ("CARE / Claim Consult (if PSD directs)", "Follow only the action or referral authorized by the PSD.", "Has the authorized next action been identified?")],
    "Potentially incorrect claim processing": [
        ("CES", "Review fictional processing, payment, and adjustment history.", "Are the processing details clear?"),
        ("UMR Admin Portal", "Compare the relevant fictional benefit and eligibility information.", "Is further plan research needed?"),
        ("Knowledge Central", "Locate the approved correction or escalation PSD.", "Is the governing PSD identified?"),
        ("CARE / Claim Consult (if PSD directs)", "Use the approved adjustment or consult path only when authorized.", "Is the next action documented?")],
    "Coordination of Benefits (COB)": [
        ("CES", "Review fictional other-insurance indicators and claim processing details.", "Is other-insurance information complete?"),
        ("UMR Admin Portal", "Review fictional coverage dates and relevant plan information.", "Are the coverage dates understood?"),
        ("Knowledge Central", "Locate the governing COB PSD; do not independently assign payer responsibility.", "Has the applicable COB procedure been identified?"),
        ("CES / CARE / Claim Consult (as directed)", "Follow the approved investigation, referral, or correction path.", "Is the next authorized step clear?")]
}

if 'answers' not in st.session_state: st.session_state.answers = {}
issue=st.sidebar.selectbox('Choose a scenario', list(WORKFLOWS))
steps=WORKFLOWS[issue]
tab1,tab2,tab3=st.tabs(['🧭 Guided wizard','📊 Progress dashboard','🔎 Research assistant'])
with tab1:
    i=st.selectbox('Investigation stage',range(len(steps)),format_func=lambda n:f'Step {n+1}: {steps[n][0]}')
    system,task,question=steps[i]
    st.subheader(f'Step {i+1} · {system}')
    st.write(task)
    st.info(question)
    key=f'{issue}:{i}'
    options=['Not reviewed','Yes','No','Uncertain / needs review']
    st.session_state.answers[key]=st.radio('Research status',options,index=options.index(st.session_state.answers.get(key,'Not reviewed')),key=f'radio:{key}')
    if st.session_state.answers[key]=='Uncertain / needs review':
        st.warning('Pause here: consult the applicable PSD or authorized support channel before proceeding.')
    elif st.session_state.answers[key]=='No':
        st.info('Identify missing information and follow the governing PSD. Do not assume that a correction is authorized.')
    elif st.session_state.answers[key]=='Yes':
        st.success('Finding recorded for this demonstration. Continue to the next stage if the approved procedure permits.')
    if i+1<len(steps): st.caption(f'Potential next stage: {steps[i+1][0]}. Confirm the order against the PSD.')
with tab2:
    done=sum(st.session_state.answers.get(f'{issue}:{j}','Not reviewed')!='Not reviewed' for j in range(len(steps)))
    st.progress(done/len(steps),text=f'{done} of {len(steps)} stages reviewed')
    for j,(sys,task,q) in enumerate(steps):
        st.write(f"**{j+1}. {sys}** | {st.session_state.answers.get(f'{issue}:{j}','Not reviewed')}")
        st.caption(task)
with tab3:
    st.subheader('Search fictional troubleshooting guidance')
    query=st.text_input('Search topics (for example: denial, benefits, COB, adjustment)')
    guides={
      'denial': 'Compare the denial category in the simulated claims view with the applicable benefit category. Verify the governing PSD before any action.',
      'benefit': 'Check fictional eligibility dates and benefit provisions. Coverage appearance alone does not establish claim payment.',
      'cob': 'Review fictional other-insurance information and coverage dates. Follow the applicable COB PSD for payer-responsibility decisions.',
      'adjust': 'Review fictional processing history and the approved adjustment PSD. Do not initiate reprocessing without authorization.',
      'psd': 'Use Knowledge Central in the approved work environment. This public demonstration intentionally contains no internal PSD text or links.'}
    matches=[(k,v) for k,v in guides.items() if query.strip() and (query.lower() in k or query.lower() in v.lower())]
    if matches:
        for k,v in matches: st.markdown(f'**{k.title()}**: {v}')
    elif query.strip(): st.info('No demo guidance found. Consult the authorized knowledge source; do not infer a workflow.')
    else: st.caption('Enter a topic to search the built-in fictional guidance.')
