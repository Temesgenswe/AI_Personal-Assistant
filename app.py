import streamlit as st
from groq import Groq
from pypdf import PdfReader
from docx import Document
from datetime import date
import io
import uuid
import hashlib
import html

# ============================================================
# AI PERSONAL ASSISTANT - VERSION 2
# Bilingual Amharic/English UI | Multi-role personalization
# Groq model: openai/gpt-oss-20b
# ============================================================

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

MODEL_NAME = "openai/gpt-oss-20b"

# ------------------------- BILINGUAL UI ----------------------

TEXT = {
    "app_name": "የግል AI ረዳት | AI Personal Assistant",
    "tagline": "አንድ ረዳት። ብዙ ድርሻዎች። አንድ የተዋሃደ የሥራ ቦታ። | One assistant. Multiple roles. One unified workspace.",
    "dashboard": "ዋና ገጽ | Dashboard",
    "chat": "ከ AI ጋር ውይይት | AI Chat",
    "roles": "የእኔ ድርሻዎች | My Roles",
    "tasks": "ተግባሮቼ | My Tasks",
    "documents": "ሰነዶች | Documents",
    "profile": "መገለጫዬ | My Profile",
    "workspace": "ንቁ የሥራ አውድ | Active Workspace",
    "personal": "የግል አውድ | Personal",
    "api_key": "Groq API Key",
    "api_help": "API keyዎን እዚህ ያስገቡ፤ በቀጣይ ለመጠቀም Streamlit Secrets ይጠቀሙ። | Enter your key here, or configure Streamlit Secrets for deployment.",
    "welcome": "እንኳን ወደ AI የግል ረዳትዎ በደህና መጡ! | Welcome to your AI Personal Assistant!",
    "welcome_sub": "የግል እና የሙያ ድርሻዎችዎን በአንድ ቦታ ያደራጁ፤ በንቁ የሥራ አውድዎ መሠረት AI እገዛ ያግኙ። | Organize your personal and professional responsibilities and get AI assistance in the context you choose.",
    "setup_title": "የመጀመሪያ ዝግጅት | Let's set up your assistant",
    "setup_note": "እነዚህ መረጃዎች ረዳቱ እርስዎንና የተለያዩ ድርሻዎችዎን እንዲረዳ ይረዳሉ። አማራጭ መረጃዎችን በኋላ ማሻሻል ይችላሉ። | This information helps the assistant understand you and your different roles. You can edit it later.",
    "your_name": "ምን ብሎ ይጥራዎት? | What should the assistant call you?",
    "preferred_language": "የ AI መልስ ቋንቋ | Preferred AI response language",
    "amharic": "አማርኛ | Amharic",
    "english": "እንግሊዝኛ | English",
    "response_style": "የመልስ ዘይቤ | Response style",
    "balanced": "መካከለኛ / Balanced",
    "concise": "አጭርና ግልጽ / Concise",
    "detailed": "ዝርዝር / Detailed",
    "roles_setup": "የሙያ እና የድርጅት ድርሻዎች | Your professional roles and organizations",
    "role_count": "ስንት ድርሻዎች ማስገባት ይፈልጋሉ? | How many roles would you like to add?",
    "role_name": "የሥራ ድርሻ / የሥራ ስም | Role / Position",
    "organization": "ድርጅት / ተቋም | Organization",
    "sector": "ዘርፍ | Sector",
    "responsibilities": "ዋና ዋና ኃላፊነቶች | Main responsibilities",
    "context": "ተጨማሪ አውድ (አማራጭ) | Additional context (optional)",
    "goals": "AI ረዳቱ በምን እንዲረዳዎት ይፈልጋሉ? | What would you like help with?",
    "other_preferences": "ተጨማሪ ምርጫዎች | Additional preferences",
    "save_start": "ጀምር | Save and start",
    "enter_name": "እባክዎ ስምዎን ያስገቡ። | Please enter your name.",
    "saved": "ዝግጅቱ ተጠናቋል! | Setup complete!",
    "nav": "ዋና ምናሌ | Main menu",
    "overview": "አጠቃላይ እይታ | Overview",
    "roles_count": "የተመዘገቡ ድርሻዎች | Professional roles",
    "open_tasks": "ያልተጠናቀቁ ተግባራት | Open tasks",
    "documents_count": "የተጨመሩ ሰነዶች | Uploaded documents",
    "quick_start": "በዚህ መንገድ ይጀምሩ | Try asking",
    "prompt_day": "ለዛሬ የሥራ እቅድ አዘጋጅልኝ። | Help me plan my day.",
    "prompt_report": "ለንቁ የሥራ አውዴ የሪፖርት አወቃቀር አዘጋጅ። | Create a report outline for my active workspace.",
    "prompt_ideas": "ለአዲስ ፕሮጀክት ሀሳቦችን አቅርብ። | Suggest ideas for a new project.",
    "prompt_study": "ይህን ርዕስ በቀላሉ አስረዳኝ። | Explain a topic in simple terms.",
    "role_add": "አዲስ ድርሻ ጨምር | Add a role",
    "role_saved": "ድርሻው ተጨምሯል። | Role added.",
    "no_roles": "እስካሁን ድርሻ አልተመዘገበም። | No professional roles added yet.",
    "task_title": "የተግባር ርዕስ | Task title",
    "due_date": "የመጨረሻ ቀን | Due date",
    "priority": "ቅድሚያ | Priority",
    "high": "ከፍተኛ | High",
    "medium": "መካከለኛ | Medium",
    "low": "ዝቅተኛ | Low",
    "add_task": "ተግባር ጨምር | Add task",
    "task_added": "ተግባሩ ተጨምሯል። | Task added.",
    "no_tasks": "ምንም ተግባር የለም። | No tasks yet.",
    "complete": "ተጠናቋል | Completed",
    "delete": "ሰርዝ | Delete",
    "upload": "ሰነድ ጫን | Upload document",
    "upload_help": "PDF፣ DOCX ወይም TXT ፋይል ይጠቀሙ። | Supported formats: PDF, DOCX, TXT.",
    "doc_name": "የሰነድ ስም | Document name",
    "doc_added": "ሰነዱ ተጨምሯል። | Document added.",
    "no_docs": "ሰነድ አልተጨመረም። | No documents uploaded yet.",
    "chat_title": "ከ AI ረዳትዎ ጋር ይወያዩ | Chat with your assistant",
    "chat_hint": "ጥያቄዎን ወይም የሚፈልጉትን እገዛ ይጻፉ... | Ask a question or describe what you need...",
    "thinking": "AI እያዘጋጀ ነው... | Thinking...",
    "api_missing": "Groq API Key ያስፈልጋል። በግራ ያለው Sidebar ውስጥ ያስገቡ። | A Groq API key is required. Enter it in the sidebar.",
    "api_error": "AI ምላሽ ማግኘት አልተቻለም። API keyዎንና የኢንተርኔት ግንኙነትዎን ያረጋግጡ። | Could not get an AI response. Check your API key and connection.",
    "profile_saved": "መገለጫው ተቀምጧል። | Profile saved.",
    "preferred_ui": "የመተግበሪያ ቋንቋ | Application language",
    "both_ui": "ሁለቱም (አማርኛ + English) | Bilingual (Amharic + English)",
    "privacy": "ግላዊነት ማስታወሻ | Privacy note",
    "privacy_text": "የሰነድ ይዘትዎ ለ AI ሲጠይቁ ወደ Groq ሊላክ ይችላል። ለማጋራት ፈቃድ ያለዎትን ሰነዶች ብቻ ይጫኑ። | Document text may be sent to Groq when you ask the AI to use it. Upload only information you are authorized to share.",
    "session_note": "ይህ ስሪት መረጃዎችን በአሁኑ Streamlit session ውስጥ ብቻ ያስቀምጣል። | This prototype stores data only in the current Streamlit session.",
    "ambiguous_note": "ጥያቄዎ ከአንድ በላይ የሥራ አውድ ጋር ሊያያዝ ከቻለ ረዳቱ ማብራሪያ ይጠይቃል። | If a request could belong to multiple workspaces, the assistant should ask you to clarify.",
    "clear_chat": "የውይይት ታሪክ አጽዳ | Clear chat history",
    "confirm_clear": "የዚህን አውድ የውይይት ታሪክ ማጽዳት ይፈልጋሉ? | Clear chat history for this workspace?",
    "yes_clear": "አጽዳ | Clear",
    "cancel": "ይቅር | Cancel",
    "sector_options": ["ትምህርት | Education", "ቴክኖሎጂ | Technology", "ንግድ | Business", "መንግሥት | Government", "ጤና | Health", "ምርምር | Research", "NGO / ልማት | NGO / Development", "ሌላ | Other"],
    "goal_options": ["የጊዜና ተግባር አስተዳደር | Task and time management", "ጽሑፍና ሰነድ ዝግጅት | Writing and document preparation", "ትምህርትና ምርምር | Teaching and research", "ንግድና አስተዳደር | Business and management", "የውሂብና ሰነድ ትንተና | Data and document analysis", "ቴክኖሎጂና ፕሮጀክት | Technology and project support", "የግል እድገትና ግቦች | Personal development and goals"],
}


def tx(key):
    return TEXT.get(key, key)


def bilingual(am, en):
    return f"{am} | {en}"

# ------------------------- SESSION STATE ---------------------


def initialize_state():
    defaults = {
        "initialized": True,
        "onboarded": False,
        "profile": {
            "name": "",
            "preferred_language": "Amharic",
            "response_style": "Balanced",
            "goals": [],
            "proactive": True,
            "ask_ambiguity": True,
        },
        "roles": [],
        "tasks": [],
        "documents": [],
        "messages": {},
        "active_workspace": "personal",
        "api_key_input": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


initialize_state()

# ------------------------- STYLING ---------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700&family=Noto+Sans+Ethiopic:wght@400;600;700&display=swap');

:root { --navy: #030359; --orange: #f27c22; --white: #ffffff; --line: #dcdcec; }

.stApp, .stApp p, .stApp label, .stApp input, .stApp textarea, .stApp button,
.stApp h1, .stApp h2, .stApp h3, .stApp li {
    font-family: 'Noto Sans', 'Noto Sans Ethiopic', sans-serif;
}
.block-container { max-width: 1080px; padding-top: 4rem; }

/* Page banner: navy block with the orange edge */
.hero {
    background: var(--navy); border-left: 10px solid var(--orange);
    border-radius: 6px 20px 20px 6px; padding: 1.8rem 2rem; margin-bottom: 1.5rem;
}
.stApp .hero h1 { color: var(--white); font-size: 1.8rem; line-height: 1.4; padding: 0; margin: 0 0 .5rem; }
.stApp .hero p { color: var(--white); margin: 0; line-height: 1.7; }

.metric-card {
    background: var(--white); border: 1px solid var(--line);
    border-bottom: 5px solid var(--orange); border-radius: 12px;
    padding: 1rem 1.2rem; margin-bottom: 1rem; min-height: 9rem;
    display: flex; flex-direction: column; justify-content: space-between;
}
.metric-label { color: var(--navy); font-size: .9rem; line-height: 1.5; }
.metric-value { color: var(--navy); font-size: 2.4rem; font-weight: 700; }

[data-testid="stForm"] { border: 1px solid var(--line); border-top: 5px solid var(--navy); border-radius: 14px; padding: 1.5rem; }

.stButton > button, .stFormSubmitButton > button {
    border: 2px solid var(--navy); border-radius: 10px; font-weight: 600; min-height: 2.8rem;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: var(--orange); border-color: var(--orange); color: var(--navy);
}
.stButton > button p { white-space: normal; overflow: visible; text-overflow: clip; line-height: 1.5; }
[data-testid="stAlertContentInfo"] { color: var(--navy); }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]) {
    background: #f4f4fb; border-left: 5px solid var(--orange);
}
[data-testid="stSidebar"] { border-right: 5px solid var(--orange); }

@media (max-width: 640px) {
    .hero { padding: 1.2rem; }
    .stApp .hero h1 { font-size: 1.35rem; }
    .metric-card { min-height: 0; }
}
</style>
""", unsafe_allow_html=True)

# ------------------------- HELPERS ---------------------------


def workspace_options():
    options = {"personal": tx("personal")}
    for role in st.session_state.roles:
        label = f"{role['role']} — {role['organization']}"
        options[role["id"]] = label
    return options


def active_workspace_name():
    return workspace_options().get(st.session_state.active_workspace, tx("personal"))


def workspace_role():
    for role in st.session_state.roles:
        if role["id"] == st.session_state.active_workspace:
            return role
    return None


def get_secret_key():
    try:
        return st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        return ""


def get_api_key():
    return get_secret_key() or st.session_state.get("api_key_input", "")


def extract_document_text(uploaded_file):
    name = uploaded_file.name.lower()
    raw = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(raw))
        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")
        return "\n".join(pages)
    if name.endswith(".docx"):
        doc = Document(io.BytesIO(raw))
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    if name.endswith(".txt"):
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError:
            return raw.decode("utf-8", errors="replace")
    raise ValueError("Unsupported file type")


def role_context(role):
    if not role:
        return "The user is working in their personal workspace."
    return (
        f"Active role: {role.get('role', '')}\n"
        f"Organization: {role.get('organization', '')}\n"
        f"Sector: {role.get('sector', '')}\n"
        f"Responsibilities: {role.get('responsibilities', '')}\n"
        f"Additional context: {role.get('context', '')}"
    )


def relevant_documents():
    wid = st.session_state.active_workspace
    return [d for d in st.session_state.documents if d["workspace_id"] == wid]


def build_system_prompt():
    profile = st.session_state.profile
    role = workspace_role()
    language = profile.get("preferred_language", "Amharic")
    style = profile.get("response_style", "Balanced")
    goals = ", ".join(profile.get("goals", [])
                      ) or "General personal and professional assistance"
    docs = relevant_documents()

    if language == "English":
        language_instruction = "Respond in clear, natural English."
    else:
        language_instruction = (
            "Respond in natural, clear Amharic (አማርኛ). Do not translate word-for-word. "
            "Keep technical terms, product names, code, and standard acronyms in English when that improves clarity. "
            "Use English only when the user explicitly requests it or when the task requires English output."
        )

    style_instruction = {
        "Concise": "Prefer concise, direct answers with clear action points.",
        "Balanced": "Give a balanced answer: clear explanations with enough practical detail.",
        "Detailed": "Give detailed, structured explanations, examples, and step-by-step guidance when useful.",
    }.get(style, "Give balanced answers.")

    behaviour = []
    if profile.get("proactive", True):
        behaviour.append("- Suggest useful next steps when they help.")
    else:
        behaviour.append("- Answer only what was asked; do not add unrequested next steps.")
    if profile.get("ask_ambiguity", True):
        behaviour.append("- If the correct role or organization is unclear, ask one concise question before preparing organization-specific content.")
    else:
        behaviour.append("- If the context is unclear, use the active workspace and state that assumption.")
    behaviour = "\n".join(behaviour)

    doc_context = ""
    if docs:
        snippets = []
        for doc in docs:
            snippets.append(
                f"\nDOCUMENT: {doc['name']}\n"
                f"{doc['text'][:8000]}"
            )
        doc_context = "\n\nRelevant documents uploaded to this workspace:\n" + \
            "\n".join(snippets)

    return f"""
You are a capable, thoughtful AI Personal Assistant for {profile.get('name') or 'the user'}.

PERSONALIZATION
- The user may have several simultaneous professional roles in different organizations.
- Current workspace: {active_workspace_name()}
- {role_context(role)}
- The user's assistance interests include: {goals}
- {language_instruction}
- {style_instruction}

WORKSPACE AND CONFIDENTIALITY RULES
- Treat the active workspace as the primary context.
- Do not mix confidential information, documents, or responsibilities from one organization/workspace into another.
- Use only documents attached to the active workspace unless the user explicitly provides other material in the current message.
{behaviour}
- The Personal workspace is for general matters and should not silently inherit organization-specific confidential details.
- Never claim to have sent emails, submitted forms, booked appointments, changed external systems, or completed actions unless an available tool actually did so.
- Be transparent about assumptions and uncertainty.
- For tasks involving current facts, tell the user when information may need verification.
- When asked to draft content, produce polished, ready-to-use material.
- For programming requests, provide complete, runnable examples where appropriate and explain setup simply.
- Do not invent facts about the user, their roles, or organizations.

{doc_context}
""".strip()


def ask_groq(user_prompt):
    api_key = get_api_key()
    if not api_key:
        return None, "missing_key"
    client = Groq(api_key=api_key)
    history = st.session_state.messages.setdefault(
        st.session_state.active_workspace, [])
    messages = [{"role": "system", "content": build_system_prompt()}]
    # Keep a bounded conversation window to control context size.
    for item in history[-12:]:
        messages.append({"role": item["role"], "content": item["content"]})
    messages.append({"role": "user", "content": user_prompt})
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.5,
        max_completion_tokens=2500,
    )
    return response.choices[0].message.content, None

# ------------------------- ONBOARDING ------------------------


def render_onboarding():
    _, centre, _ = st.columns([1, 6, 1])
    with centre:
        onboarding_body()


def onboarding_body():
    st.markdown(
        f'<div class="hero"><h1>{tx("welcome")}</h1><p>{tx("welcome_sub")}</p></div>',
        unsafe_allow_html=True,
    )
    st.subheader(tx("setup_title"))
    st.caption(tx("setup_note"))

    with st.form("onboarding_form"):
        st.markdown(f"### 1. {bilingual('ስለ እርስዎ', 'About you')}")
        name = st.text_input(tx("your_name"), placeholder="e.g. Alex")
        preferred_language = st.radio(
            tx("preferred_language"),
            [tx("amharic"), tx("english")],
            horizontal=True,
        )
        response_style = st.selectbox(
            tx("response_style"),
            [tx("balanced"), tx("concise"), tx("detailed")],
        )

        st.markdown("---")
        st.markdown(f"### 2. {tx('roles_setup')}")
        role_count = st.number_input(
            tx("role_count"), min_value=0, max_value=6, value=1, step=1)
        role_inputs = []
        for i in range(int(role_count)):
            with st.expander(bilingual(f"ድርሻ {i+1}", f"Role {i+1}"), expanded=(i == 0)):
                role_name = st.text_input(
                    tx("role_name"), key=f"on_role_name_{i}")
                organization = st.text_input(
                    tx("organization"), key=f"on_org_{i}")
                sector = st.selectbox(
                    tx("sector"), TEXT["sector_options"], key=f"on_sector_{i}")
                responsibilities = st.text_area(
                    tx("responsibilities"),
                    key=f"on_resp_{i}",
                    placeholder=bilingual("ለምሳሌ፦ ቡድን መምራት፣ ማስተማር፣ ፕሮጀክት ማስተዳደር...",
                                          "e.g. Teaching, team leadership, project management..."),
                )
                extra_context = st.text_area(
                    tx("context"), key=f"on_context_{i}", height=70)
                role_inputs.append({
                    "role": role_name.strip(),
                    "organization": organization.strip(),
                    "sector": sector,
                    "responsibilities": responsibilities.strip(),
                    "context": extra_context.strip(),
                })

        st.markdown("---")
        st.markdown(f"### 3. {tx('goals')}")
        goals = st.multiselect(tx("goals"), TEXT["goal_options"])
        st.markdown("---")
        st.markdown(f"### 4. {tx('other_preferences')}")
        proactive = st.checkbox(
            bilingual("ረዳቱ ተጨማሪ ሀሳቦችንና የሚቀጥሉ እርምጃዎችን እንዲያቀርብ",
                      "Allow the assistant to suggest useful next steps"),
            value=True,
        )
        ask_ambiguity = st.checkbox(
            bilingual("የሥራ አውድ ግልጽ ካልሆነ ማብራሪያ እንዲጠይቅ",
                      "Ask me when the correct workspace is unclear"),
            value=True,
        )
        submitted = st.form_submit_button(
            tx("save_start"), type="primary", width="stretch")

    if submitted:
        if not name.strip():
            st.error(tx("enter_name"))
            return
        lang = "Amharic" if preferred_language == tx("amharic") else "English"
        style = "Concise" if response_style == tx("concise") else (
            "Detailed" if response_style == tx("detailed") else "Balanced")
        st.session_state.profile = {
            "name": name.strip(),
            "preferred_language": lang,
            "response_style": style,
            "goals": goals,
            "proactive": proactive,
            "ask_ambiguity": ask_ambiguity,
        }
        st.session_state.roles = []
        for role_data in role_inputs:
            if role_data["role"] or role_data["organization"]:
                role_data["id"] = str(uuid.uuid4())
                st.session_state.roles.append(role_data)
        st.session_state.onboarded = True
        st.session_state.active_workspace = "personal"
        st.success(tx("saved"))
        st.rerun()

# ------------------------- SIDEBAR ---------------------------


def render_sidebar():
    with st.sidebar:
        st.markdown("## 🤖 AI Assistant")
        st.caption("gCODE Technologies | Version 2")
        st.markdown("---")
        if not get_secret_key():
            st.markdown(f"**{tx('api_key')}**")
            st.text_input(
                tx("api_key"),
                type="password",
                key="api_key_input",
                help=tx("api_help"),
                label_visibility="collapsed",
                placeholder="gsk_...",
            )
            st.caption(tx("api_help"))
            st.markdown("---")

        st.markdown(f"**{tx('workspace')}**")
        options = workspace_options()
        keys = list(options.keys())
        current = st.session_state.active_workspace
        if current not in keys:
            current = "personal"
        selected = st.selectbox(
            tx("workspace"),
            keys,
            format_func=lambda key: options[key],
            index=keys.index(current),
            label_visibility="collapsed",
        )
        if selected != st.session_state.active_workspace:
            st.session_state.active_workspace = selected
            st.rerun()

        st.markdown("---")
        pages = {
            tx("dashboard"): "dashboard",
            tx("chat"): "chat",
            tx("roles"): "roles",
            tx("tasks"): "tasks",
            tx("documents"): "documents",
            tx("profile"): "profile",
        }
        selected_page = st.radio(
            tx("nav"),
            list(pages.keys()),
            label_visibility="collapsed",
            key="navigation",
        )
        st.markdown("---")
        st.caption(f"Model: `{MODEL_NAME}`")
        st.caption(tx("session_note"))
        return pages[selected_page]

# ------------------------- DASHBOARD -------------------------


def start_quick_prompt(prompt):
    st.session_state.quick_prompt = prompt
    st.session_state.navigation = tx("chat")


def render_dashboard():
    name = html.escape(st.session_state.profile.get("name", ""))
    st.markdown(
        f'<div class="hero"><h1>{bilingual("እንኳን ደህና መጡ", "Welcome")}, {name}</h1>'
        f'<p>{tx("tagline")}</p></div>',
        unsafe_allow_html=True,
    )
    open_tasks = sum(1 for t in st.session_state.tasks if not t["done"])
    c1, c2, c3 = st.columns(3)
    metrics = [
        (c1, tx("roles_count"), len(st.session_state.roles), "🧭"),
        (c2, tx("open_tasks"), open_tasks, "📌"),
        (c3, tx("documents_count"), len(st.session_state.documents), "📄"),
    ]
    for col, label, value, emoji in metrics:
        with col:
            st.markdown(
                f'<div class="metric-card"><div class="metric-label">{emoji} {label}</div>'
                f'<div class="metric-value">{value}</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown("### " + tx("overview"))
    st.markdown(f"**{tx('workspace')}:** {active_workspace_name()}")
    role = workspace_role()
    if role:
        st.info(
            f"**{role['role']} — {role['organization']}**  \n{role.get('responsibilities') or ''}")
    else:
        st.info(bilingual("አሁን በግል አውድ ውስጥ ነዎት።",
                "You are currently in your Personal workspace."))

    st.markdown("### " + tx("quick_start"))
    prompts = [
        tx("prompt_day"),
        tx("prompt_report"),
        tx("prompt_ideas"),
        tx("prompt_study"),
    ]
    cols = st.columns(2)
    for i, prompt in enumerate(prompts):
        with cols[i % 2]:
            st.button(prompt, width="stretch", key=f"quick_{i}",
                      on_click=start_quick_prompt, args=(prompt,))

# ------------------------- CHAT -------------------------------


def render_chat():
    st.title(tx("chat_title"))
    st.caption(f"{tx('workspace')}: **{active_workspace_name()}**")
    if not get_api_key():
        st.warning(tx("api_missing"))

    history = st.session_state.messages.setdefault(
        st.session_state.active_workspace, [])
    for item in history:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

    prompt = None
    if st.session_state.get("quick_prompt"):
        prompt = st.session_state.pop("quick_prompt")
    typed_prompt = st.chat_input(tx("chat_hint"))
    if typed_prompt:
        prompt = typed_prompt

    if prompt:
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner(tx("thinking")):
                try:
                    answer, error = ask_groq(prompt)
                    if error == "missing_key":
                        st.warning(tx("api_missing"))
                    elif answer:
                        st.markdown(answer)
                        history.append({"role": "user", "content": prompt})
                        history.append(
                            {"role": "assistant", "content": answer})
                        st.rerun()
                    else:
                        st.error(tx("api_error"))
                except Exception as exc:
                    st.error(f"{tx('api_error')} ({str(exc)})")

    with st.expander(tx("clear_chat")):
        st.write(tx("confirm_clear"))
        if st.button(tx("yes_clear"), key="clear_current_chat"):
            st.session_state.messages[st.session_state.active_workspace] = []
            st.rerun()

# ------------------------- ROLES ------------------------------


def render_roles():
    st.title(tx("roles"))
    if not st.session_state.roles:
        st.info(tx("no_roles"))
    for role in st.session_state.roles:
        with st.expander(f"🧭 {role['role']} — {role['organization']}"):
            st.write(f"**{tx('sector')}:** {role.get('sector', '')}")
            st.write(
                f"**{tx('responsibilities')}:** {role.get('responsibilities', '')}")
            if role.get("context"):
                st.write(f"**{tx('context')}:** {role['context']}")
            if st.button(tx("delete"), key=f"delete_role_{role['id']}"):
                st.session_state.roles = [
                    r for r in st.session_state.roles if r["id"] != role["id"]]
                st.session_state.tasks = [
                    t for t in st.session_state.tasks if t["workspace_id"] != role["id"]]
                st.session_state.documents = [
                    d for d in st.session_state.documents if d["workspace_id"] != role["id"]]
                st.session_state.messages.pop(role["id"], None)
                if st.session_state.active_workspace == role["id"]:
                    st.session_state.active_workspace = "personal"
                st.rerun()

    st.markdown("---")
    st.subheader(tx("role_add"))
    with st.form("add_role_form"):
        role_name = st.text_input(tx("role_name"))
        organization = st.text_input(tx("organization"))
        sector = st.selectbox(tx("sector"), TEXT["sector_options"])
        responsibilities = st.text_area(tx("responsibilities"))
        extra_context = st.text_area(tx("context"))
        add = st.form_submit_button(tx("role_add"), type="primary")
    if add:
        if not role_name.strip() or not organization.strip():
            st.error(bilingual("የድርሻ ስምና ድርጅት ያስፈልጋሉ።",
                     "Role and organization are required."))
        else:
            st.session_state.roles.append({
                "id": str(uuid.uuid4()),
                "role": role_name.strip(),
                "organization": organization.strip(),
                "sector": sector,
                "responsibilities": responsibilities.strip(),
                "context": extra_context.strip(),
            })
            st.success(tx("role_saved"))
            st.rerun()

# ------------------------- TASKS ------------------------------


def render_tasks():
    st.title(tx("tasks"))
    with st.form("new_task_form"):
        title = st.text_input(tx("task_title"))
        col1, col2 = st.columns(2)
        with col1:
            due = st.date_input(tx("due_date"), value=date.today())
        with col2:
            priority_label = st.selectbox(
                tx("priority"), [tx("medium"), tx("high"), tx("low")])
        submitted = st.form_submit_button(tx("add_task"), type="primary")
    if submitted:
        if title.strip():
            priority = "High" if priority_label == tx("high") else (
                "Low" if priority_label == tx("low") else "Medium")
            st.session_state.tasks.append({
                "id": str(uuid.uuid4()),
                "title": title.strip(),
                "due": due.isoformat(),
                "priority": priority,
                "done": False,
                "workspace_id": st.session_state.active_workspace,
            })
            st.success(tx("task_added"))
            st.rerun()
        else:
            st.error(bilingual("የተግባር ርዕስ ያስፈልጋል።",
                     "Please enter a task title."))

    st.markdown("---")
    scoped_tasks = [t for t in st.session_state.tasks if t["workspace_id"]
                    == st.session_state.active_workspace]
    if not scoped_tasks:
        st.info(tx("no_tasks"))
    for task in sorted(scoped_tasks, key=lambda x: (x["done"], x["due"])):
        col1, col2, col3 = st.columns([0.08, 0.68, 0.24])
        with col1:
            checked = st.checkbox(
                tx("complete"),
                value=task["done"],
                key=f"task_done_{task['id']}",
                label_visibility="collapsed",
            )
            if checked != task["done"]:
                task["done"] = checked
                st.rerun()
        with col2:
            label = f"~~{task['title']}~~" if task["done"] else f"**{task['title']}**"
            st.markdown(label)
            st.caption(
                f"{tx('due_date')}: {task['due']} · {tx('priority')}: {task['priority']}")
        with col3:
            if st.button(tx("delete"), key=f"task_delete_{task['id']}"):
                st.session_state.tasks = [
                    t for t in st.session_state.tasks if t["id"] != task["id"]]
                st.rerun()

# ------------------------- DOCUMENTS --------------------------


def render_documents():
    st.title(tx("documents"))
    st.caption(tx("upload_help"))
    st.info(tx("privacy_text"))
    if st.session_state.pop("doc_flash", False):
        st.success(tx("doc_added"))
    uploaded = st.file_uploader(
        tx("upload"),
        type=["pdf", "docx", "txt"],
        accept_multiple_files=False,
        key=f"uploader_{st.session_state.active_workspace}_{st.session_state.get('upload_round', 0)}",
    )
    if uploaded is not None:
        file_hash = hashlib.sha256(uploaded.getvalue()).hexdigest()
        already_added = any(
            d["hash"] == file_hash and d["workspace_id"] == st.session_state.active_workspace
            for d in st.session_state.documents
        )
        if not already_added:
            try:
                content = extract_document_text(uploaded)
                if not content.strip():
                    st.warning(bilingual("ከዚህ ፋይል ሊነበብ የሚችል ጽሑፍ አልተገኘም።",
                               "No readable text was extracted from this file."))
                else:
                    st.session_state.documents.append({
                        "id": str(uuid.uuid4()),
                        "name": uploaded.name,
                        "text": content[:30000],
                        "hash": file_hash,
                        "workspace_id": st.session_state.active_workspace,
                    })
                    st.session_state.doc_flash = True
                    st.session_state.upload_round = st.session_state.get("upload_round", 0) + 1
                    st.rerun()
            except Exception as exc:
                st.error(
                    f"{bilingual('ፋይሉን ማንበብ አልተቻለም።', 'Could not read the file.')} {exc}")

    st.markdown("---")
    docs = relevant_documents()
    if not docs:
        st.info(tx("no_docs"))
    for doc in docs:
        with st.expander(f"📄 {doc['name']}"):
            st.caption(f"{len(doc['text']):,} characters extracted")
            st.text(doc["text"][:1500] +
                    ("..." if len(doc["text"]) > 1500 else ""))
            if st.button(tx("delete"), key=f"delete_doc_{doc['id']}"):
                st.session_state.documents = [
                    d for d in st.session_state.documents if d["id"] != doc["id"]]
                st.rerun()

# ------------------------- PROFILE ----------------------------


def render_profile():
    st.title(tx("profile"))
    profile = st.session_state.profile
    with st.form("profile_form"):
        name = st.text_input(tx("your_name"), value=profile.get("name", ""))
        language = st.radio(
            tx("preferred_language"),
            [tx("amharic"), tx("english")],
            index=0 if profile.get("preferred_language") == "Amharic" else 1,
            horizontal=True,
        )
        current_style = profile.get("response_style", "Balanced")
        style_labels = [tx("balanced"), tx("concise"), tx("detailed")]
        style_index = {"Balanced": 0, "Concise": 1,
                       "Detailed": 2}.get(current_style, 0)
        style = st.selectbox(tx("response_style"),
                             style_labels, index=style_index)
        goals = st.multiselect(
            tx("goals"),
            TEXT["goal_options"],
            default=profile.get("goals", []),
        )
        proactive = st.checkbox(
            bilingual("ተጨማሪ ሀሳቦችን አቅርብ", "Suggest useful next steps"),
            value=profile.get("proactive", True),
        )
        ask_ambiguity = st.checkbox(
            bilingual("አውድ ግልጽ ካልሆነ ጠይቅ", "Ask when workspace is unclear"),
            value=profile.get("ask_ambiguity", True),
        )
        save = st.form_submit_button(bilingual("መገለጫ አስቀምጥ", "Save profile"), type="primary")
    if save:
        if not name.strip():
            st.error(tx("enter_name"))
        else:
            st.session_state.profile = {
                "name": name.strip(),
                "preferred_language": "Amharic" if language == tx("amharic") else "English",
                "response_style": "Concise" if style == tx("concise") else ("Detailed" if style == tx("detailed") else "Balanced"),
                "goals": goals,
                "proactive": proactive,
                "ask_ambiguity": ask_ambiguity,
            }
            st.success(tx("profile_saved"))
            st.rerun()

    st.markdown("---")
    st.subheader(tx("privacy"))
    st.caption(tx("privacy_text"))
    st.caption(tx("session_note"))
    st.caption(tx("ambiguous_note"))

# ------------------------- MAIN APP ---------------------------


if not st.session_state.onboarded:
    render_onboarding()
else:
    page = render_sidebar()
    if page == "dashboard":
        render_dashboard()
    elif page == "chat":
        render_chat()
    elif page == "roles":
        render_roles()
    elif page == "tasks":
        render_tasks()
    elif page == "documents":
        render_documents()
    elif page == "profile":
        render_profile()
