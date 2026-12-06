"""The screen. All the rules live in coach/turn.py.

Run it from the project folder:
    .venv/bin/streamlit run streamlit_app.py
"""

import streamlit as st

from coach import turn
from coach.llm import load_settings

OPENING = "Tell me, in your own words, about an experience you want to turn into a STAR story."

settings = load_settings()
st.set_page_config(page_title=settings["name"])

# Streamlit reruns this whole file after every click. session_state is what survives a rerun.
if "coach" not in st.session_state:
    st.session_state.coach = turn.new_session()
    st.session_state.chat = []  # (who, text) pairs shown on screen
    st.session_state.notice = None
state = st.session_state.coach


# Button callbacks run before the rerun, so the screen below always shows the latest state.
def send():
    text = st.session_state.box
    before = state["messages_sent"]
    st.session_state.notice = turn.add_user_text(state, text)
    if state["return_to_box"] is None:
        if state["messages_sent"] > before:  # it was sent
            if state["current"] and not st.session_state.notice:
                st.session_state.chat += [("user", text), ("assistant", state["current"]["question"])]
            else:
                st.session_state.chat.append(("user", text))
            st.session_state.box = ""
    else:
        st.session_state.box = state["return_to_box"]


def skip():
    turn.skip(state)
    st.session_state.notice = None
    if state["current"]:
        st.session_state.chat.append(("assistant", state["current"]["question"]))


def finish():
    st.session_state.notice = turn.finish(state)


def start_new_story():
    turn.new_story(state)
    st.session_state.chat = []
    st.session_state.notice = None
    st.session_state.box = ""


st.title(settings["name"])
with st.chat_message("assistant"):
    st.text(OPENING)
for who, text in st.session_state.chat:
    with st.chat_message(who):
        st.text(text)

if st.session_state.notice:
    st.warning(st.session_state.notice)
if state["messages_sent"] and not state["finished"]:
    if turn.should_suggest_stop(state):
        st.info("This is a good place to stop. Finish when you like, or keep going.")
    if not state["current"]:
        st.caption("No question right now. Add more, or press Finish.")

closed = turn.input_closed(state)
if closed:
    st.info(f"You've used all {settings['max_messages']} messages. Finish and download still work.")
with st.form("send_form"):
    st.text_area("Your words", key="box", disabled=closed)
    st.form_submit_button("Send", type="primary", on_click=send, disabled=closed)
st.caption(f"Messages used: {state['messages_sent']} of {settings['max_messages']}")
if state["usage"]:
    used = turn.usage_summary(state)
    st.caption(f"Model calls: {used['calls']} | tokens in: {used['input_tokens']}, out: {used['output_tokens']}")

left, right = st.columns(2)
left.button("Skip question", on_click=skip, disabled=not state["current"])
right.button("Finish", type="primary", on_click=finish, disabled=state["finished"] and state["rewrite"] is not None)

if state["messages_sent"]:
    st.subheader("Coach's estimate")
    for part in turn.PARTS:
        label = " (no number)" if part == "result" and turn.result_has_no_number(state) else ""
        st.write(f"**{part.title()}:** {state['parts'][part]}{label}")

    if state["rewrite"]:
        st.subheader("Polished rewrite")
        st.text(state["rewrite"])
        st.caption("Check it against your draft. The rewrite is not part of the download.")

    st.subheader("Your draft, in your own sentences")
    draft = turn.build_draft(state)
    st.text(draft)
    st.download_button("Download draft", draft, file_name="star_draft.txt", type="primary")
    st.caption("To continue later, paste the downloaded draft into the box above.")

    st.divider()
    st.caption("Starting a new story clears this one and can't be undone, so download your draft first.")
    st.button("Start a new story", type="primary", on_click=start_new_story)
