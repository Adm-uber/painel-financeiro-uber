from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Painel financeiro 2026 – Uber Licht, Adesso e Francesco",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove margens padrão do Streamlit para o painel ocupar 100% da tela
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
            max-width: 100%;
        }
        header[data-testid="stHeader"] {
            display: none;
        }
        footer {
            display: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

base_dir = Path(__file__).parent
html_candidates = [
    base_dir / "Painel_financeiro_2026_sem_travas.html",
    base_dir / "Painel_financeiro_2026.html",
    base_dir / "index.html",
]

html_file = next((p for p in html_candidates if p.exists()), None)

if html_file is None:
    html_files = sorted(base_dir.glob("*.html"))
    html_file = html_files[0] if html_files else None

if html_file is None:
    st.error("Nenhum arquivo HTML encontrado na raiz do repositório.")
else:
    html_code = html_file.read_text(encoding="utf-8")
    components.html(html_code, height=2400, scrolling=True)
