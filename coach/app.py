import streamlit as st
from pathlib import Path
from styles import load_css
from components import module_card
from modules import load_modules, recommend_modules, load_challenges

# ------------------------------------------------------
# Page configuration
# ------------------------------------------------------

st.set_page_config(
    page_title="Healthcare Decision Intelligence Companion",
    page_icon="📊",
    layout="wide"
)

load_css()

# ------------------------------------------------------
# Paths
# ------------------------------------------------------

repo_root = Path(__file__).parent.parent
book_cover = repo_root / "images" / "BookCover.png"

# ------------------------------------------------------
# Landing page
# ------------------------------------------------------

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    <div class="top-panel">

    <h1 class="hero-title">
    Healthcare Decision Intelligence Companion
    </h1>

    <p class="hero-subtitle">
    Helping healthcare leaders use data, evidence, evaluation and AI to make better healthcare decisions.
    </p>

    <p class="hero-tagline">
     Interpret data, challenge assumptions and make better decisions.
     </p>

    <div class="hero-badge">
    📘 Based on the Healthcare Decision Intelligence Series
    </div>

    </div>
    """, unsafe_allow_html=True)

with col2:
    if book_cover.exists():
        st.image(book_cover, width=300)

        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            st.link_button(
                "View Book Details",
                "https://ckaur5689.github.io/DecisionIntelligence/"
            )

    else:
        st.warning("Book cover image not found.")

st.markdown(
    "<p style='text-align:center; color:#6B7280; font-weight:700;'>"
    "What challenge are you facing today?"
    "</p>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#6B7280;'>"
    "Choose a common healthcare data, analysis, evaluation challenge below, or describe your own."
    "</p>",
    unsafe_allow_html=True
)

# ------------------------------------------------------
# Challenge questions
# ------------------------------------------------------

challenge_questions = load_challenges()

# ------------------------------------------------------
# Session state
# ------------------------------------------------------

if "selected_challenge" not in st.session_state:
    st.session_state.selected_challenge = None

if "question_text" not in st.session_state:
    st.session_state.question_text = ""


def select_challenge(challenge_name):
    """Select a challenge and populate the text area with its first question."""
    st.session_state.selected_challenge = challenge_name
    st.session_state.question_text = challenge_questions[challenge_name][0]


def update_question_from_dropdown(dropdown_key):
    """Copy the selected example question into the editable text area."""
    selected_value = st.session_state[dropdown_key]

    if selected_value == "Write my own question":
        st.session_state.question_text = ""
    elif selected_value != "Choose a question":
        st.session_state.question_text = selected_value


# ------------------------------------------------------
# Challenge cards
# ------------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.button(
        "📊\n\nUnderstanding Data & Dashboards",
        key="dashboard_card",
        use_container_width=True,
        on_click=select_challenge,
        args=("Understanding Data & Dashboards",)
    )

with col2:
    st.button(
        "🧪\n\nEvaluation & Evidence",
        key="evaluation_card",
        use_container_width=True,
        on_click=select_challenge,
        args=("Evaluation & Evidence",)
    )

with col3:
    st.button(
        "👥\n\nPopulations & Fair Comparisons",
        key="population_card",
        use_container_width=True,
        on_click=select_challenge,
        args=("Populations & Fair Comparisons",)
    )

col1, col2, col3 = st.columns(3)

with col1:
    st.button(
        "🎯\n\nRisk, Modelling & Uncertainty",
        key="risk_card",
        use_container_width=True,
        on_click=select_challenge,
        args=("Risk, Modelling & Uncertainty",)
    )

with col2:
    st.button(
        "🏥\n\nPathways, Demand & Flow",
        key="capacity_card",
        use_container_width=True,
        on_click=select_challenge,
        args=("Pathways, Demand & Flow",)
    )

with col3:
    st.button(
        "💷\n\nValue & Health Economics",
        key="economics_card",
        use_container_width=True,
        on_click=select_challenge,
        args=("Value & Health Economics",)
    )


# ------------------------------------------------------
# Example-question dropdown
# ------------------------------------------------------

if st.session_state.selected_challenge:

    selected_challenge = st.session_state.selected_challenge

    st.markdown(
        f"### {selected_challenge}"
    )

    st.markdown(
        "Choose a common question, or write your own below."
    )

    dropdown_key = (
        "question_choice_"
        + selected_challenge.lower().replace(" ", "_").replace("&", "and")
    )

    question_options = (
        ["Choose a question"]
        + challenge_questions[selected_challenge]
        + ["Write my own question"]
    )

    st.selectbox(
        "Useful starting questions",
        options=question_options,
        key=dropdown_key,
        on_change=update_question_from_dropdown,
        args=(dropdown_key,)
    )

else:
    st.info(
        "Choose one of the challenge areas above, or describe your own question below."
    )


# ------------------------------------------------------
# Editable question
# ------------------------------------------------------

st.markdown(
    """
    <p style="
        text-align:center;
        color:#374151;
        font-weight:700;
        font-size:1.2rem;
    ">
        Or describe your own challenge
    </p>
    """,
    unsafe_allow_html=True
)

user_input = st.text_area(
    "Describe your challenge in your own words",
    key="question_text",
    height=140,
    placeholder=(
        "For example: We introduced a frailty pathway and admissions "
        "have fallen. Has it actually made a difference?"
    )
)

# ------------------------------------------------------
# Recommend button
# ------------------------------------------------------

st.markdown(
    "<p style='text-align:center; color:#6B7280;'>"
    "Ready to see which learning modules can help?"
    "</p>",
    unsafe_allow_html=True
)
col1, col2, col3 = st.columns([1,2,1])

with col2:
    recommend = st.button(
        "🔍 Recommend Learning Modules",
        type="primary",
        use_container_width=True
    )

# ------------------------------------------------------
# Recommendations
# ------------------------------------------------------

if recommend:

    if not user_input.strip():
        st.warning("Please describe your question first.")

    else:

        recommendations = recommend_modules(user_input)

        if len(recommendations) == 0:

            st.warning(
                "No matching modules were found.\n\n"
                "Try including words such as evaluation, dashboard, variation, AI, inequalities or population."
            )

        else:

            st.subheader("📚 Recommended Modules")

            for module in recommendations:
                module_card(module)
                
# ------------------------------------------------------
# Module library
# ------------------------------------------------------

st.divider()

st.markdown(
    """
    <h2 style="
        color:#1F2937;
        font-weight:700;
        margin-top:20px;
        margin-bottom:15px;
    ">
        📚 Browse Module Library
    </h2>
    """,
    unsafe_allow_html=True
)

modules = load_modules()

pathways = sorted(
    list(
        set(
            module["pathway"]
            for module in modules
        )
    )
)

selected_pathway = st.selectbox(
    "Learning pathway",
    ["All"] + pathways
)

for module in modules:

    if (
        selected_pathway == "All"
        or module["pathway"] == selected_pathway
    ):

        with st.expander(module["title"]):

            st.write(f"**Learning pathway:** {module['pathway']}")

            st.write("**Keywords**")

            st.write(", ".join(module["keywords"]))

            if "module_url" in module:
                st.link_button(
                    "Open Module",
                    module["module_url"]
                )
