# Evidence browser, not an automated eligibility determination.
def show_country_evidence(st, sheets, show_sources):
    st.subheader('Germany and United Kingdom — research evidence')
    country = st.selectbox('Evidence country', ['Germany', 'United Kingdom'], key='evidence_country')
    topics = ['Employment Rules', 'Regional Rules', 'Immigration Rules', 'Education Rules', 'Scholarship Rules', 'Business Rules', 'Internship Rules', 'Volunteering Rules', 'Financial Rules']
    topic = st.selectbox('Evidence topic', topics, key='evidence_topic')
    frame = sheets.get(topic)
    if frame is None:
        st.info('No evidence table available.')
        return
    for _, row in frame[frame['country'] == country].iterrows():
        with st.expander(row['rule_id'] + ' — ' + (row.get('rule') or row.get('state', ''))):
            for field in ['age', 'scope', 'conditions', 'exceptions', 'status', 'status_check']:
                if row.get(field):
                    st.write(field.replace('_', ' ').title() + ': ' + row[field])
            show_sources(row.get('source_ids', ''))
    st.caption('Preliminary records are not confirmed legal advice. Check current official requirements.')
