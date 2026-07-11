
import streamlit as st
from services.translator import t

def render():
    st.markdown(f"### {t('About This Portal')}")

    st.markdown(f"""
#### {t('The Portal')}
{t('The Tamil Nadu Government Schemes Portal is a single digital window where citizens can discover, understand, and check their eligibility for welfare schemes offered by the Government of Tamil Nadu across departments such as Social Welfare, Education, Health, Agriculture, Housing, and Labour.')}

#### {t('Our Objectives')}
- {t('Make scheme information accessible to every citizen, in both English and Tamil.')}
- {t('Remove confusion around eligibility by offering an instant, rule-based eligibility checker.')}
- {t('Reduce the need for citizens to visit multiple offices just to find out what they qualify for.')}
- {t('Provide a transparent, searchable record of every active, closing, and closed scheme.')}

#### {t('Benefits to Citizens')}
- {t('One portal for hundreds of schemes — no more scattered department websites.')}
- {t('Instant eligibility results with clear reasons.')}
- {t('An AI Assistant available 24/7 to answer common questions.')}
- {t('Bilingual interface (English & Tamil) so language is never a barrier.')}

#### {t('Government Transparency')}
{t('Every scheme listed here includes its department, eligibility rules, benefits, required documents, and an official government link, so citizens can always verify details at the source.')}

#### {t('Digital Services')}
{t('This portal is part of the wider push toward e-Governance in Tamil Nadu, making public services faster, fairer, and more accountable through technology.')}
""")
