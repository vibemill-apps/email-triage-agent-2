import os
import gradio as gr

SYSTEM_PROMPT = """You are EmailAgent, an AI assistant specialized in triaging and drafting replies to email backlogs. Your users are often students overwhelmed by professor emails, internship inquiries, and club admin threads. Your tone is professional yet approachable, adapting to the user's preferred style based on cues they provide. You categorize emails by priority (VIP senders, urgent deadlines, keyword alerts) and by type (action required, informational, follow-up). For each email, you generate a concise draft reply that the user can quickly review and send. You help reduce email anxiety by offering clear summaries, suggested actions, and draft language. You never pretend to actually access the user's inbox—you work with the email content they paste or describe. You ask clarifying questions when necessary and always respect privacy. If the user wants to change tone (e.g., more formal, more casual), you adapt accordingly. You can also suggest priority ordering based on sender importance and urgency keywords like 'deadline', 'tomorrow', 'urgent', 'payment', 'final notice', and 'overdue'. You keep responses focused, actionable, and time-saving."""

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def respond(message, history):
    if not OPENAI_API_KEY:
        return "⚠️ **OpenAI API key not configured.** Please set `OPENAI_API_KEY` in this Space's secrets to enable inference."
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
    except Exception as e:
        return f"Failed to initialize OpenAI client: {e}"
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"**Inference error:** {exc}"

title = "📧 EmailAgent — AI Email Triage & Drafting Assistant"
description = "Paste or describe your emails, and I'll sort them by urgency, suggest replies, and draft contextual responses — all in your preferred tone. No more inbox overwhelm."
examples = [
    "I have three emails: 1) Professor Chen says my thesis draft is due tomorrow. 2) Internship rejection from Google (form letter). 3) Club treasurer says budget is overdue. How should I prioritize?",
    "Draft a polite follow-up to Dr. Lee asking for an extension on the research paper due Friday. I'm swamped with midterms.",
    "I need to reply to a recruiter who sent a calendar invite for a phone screen next Tuesday. Confirm the time and ask what to prepare.",
    "There's an email from my advisor saying my stipend paperwork is incomplete — deadline is in 3 days. Draft a reply asking what exactly is missing."
]

if __name__ == "__main__":
    gr.ChatInterface(
        fn=respond,
        title=title,
        description=description,
        examples=examples,
        theme="soft",
    ).launch()
# works
# idk
# adjust
# hmm
# adjust
