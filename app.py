"""Streamlit user interface for the Medical Text Processing project."""

import csv
import html
import io
from collections import Counter

import streamlit as st

from chunker import analyze_text
from medical_terms import MEDICAL_TERMS, extract_medical_terms

SAMPLE_TEXT = (
    "The patient reports a persistent headache and fever. "
    "The note also mentions a sore throat and cough. "
    "The medical history lists asthma, and the note mentions paracetamol. "
    "A blood test and chest X-ray were requested."
)

st.set_page_config(
    page_title="Medical Text Processing",
    page_icon="🩺",
    layout="wide",
)

st.title("🩺 Medical Text Processing")
st.write(
    "An educational NLP project that analyzes medical-style text using "
    "tokenization, POS tagging, rule-based phrase chunking, and dictionary-based term extraction."
)

st.warning(
    "Educational demo only: this app finds terms from a small built-in dictionary. "
    "It does not diagnose, assess urgency, recommend treatment, or understand full clinical context. "
    "Do not use it to make healthcare decisions or upload identifiable patient records."
)

with st.sidebar:
    st.header("About this project")
    st.markdown(
        "**NLP techniques**\n"
        "- Sentence and word tokenization\n"
        "- Part-of-Speech (POS) tagging\n"
        "- Regex-based phrase chunking\n"
        "- Medical term dictionary matching"
    )
    st.caption(
        "The term lists are examples for learning. They are not comprehensive medical vocabularies."
    )

input_mode = st.radio(
    "Choose your input method",
    ["Type or paste text", "Upload a .txt file"],
    horizontal=True,
)

text_to_analyze = ""
if input_mode == "Type or paste text":
    text_to_analyze = st.text_area(
        "Enter medical-style text",
        value=SAMPLE_TEXT,
        height=180,
        placeholder="Paste a short medical-style paragraph here...",
    )
else:
    uploaded_file = st.file_uploader("Choose a UTF-8 .txt file", type=["txt"])
    if uploaded_file is not None:
        try:
            text_to_analyze = uploaded_file.getvalue().decode("utf-8")
            st.success(f"Loaded: {uploaded_file.name}")
        except UnicodeDecodeError:
            st.error("This file could not be read as UTF-8. Save it as UTF-8 and try again.")

analyze_button = st.button("Analyze text", type="primary", use_container_width=True)


def make_csv(phrase_rows: list[dict], medical_rows: list[dict]) -> str:
    """Create one CSV containing both phrase chunks and medical term matches."""
    output = io.StringIO()
    writer = csv.DictWriter(
        output,
        fieldnames=["result_type", "category", "text", "sentence"],
    )
    writer.writeheader()
    for row in phrase_rows:
        writer.writerow(
            {
                "result_type": "Phrase chunk",
                "category": row["category"],
                "text": row["text"],
                "sentence": row["sentence"],
            }
        )
    for row in medical_rows:
        writer.writerow(
            {
                "result_type": "Medical term",
                "category": row["category"],
                "text": row["term"],
                "sentence": row["sentence"],
            }
        )
    return output.getvalue()


def make_highlighted_text(source: str, matches: list[dict]) -> str:
    """Build safely escaped HTML with matched dictionary terms highlighted."""
    category_colors = {
        "Symptoms": "#fee2e2",
        "Conditions": "#dbeafe",
        "Medicines": "#dcfce7",
        "Tests and procedures": "#fef3c7",
        "Body parts": "#f3e8ff",
    }
    parts = []
    cursor = 0
    for match in matches:
        start, end = match["start"], match["end"]
        if start < cursor:
            continue
        parts.append(html.escape(source[cursor:start]))
        color = category_colors.get(match["category"], "#e5e7eb")
        parts.append(
            '<mark style="background-color:' + color + '; padding:2px 4px; '
            'border-radius:4px;">' + html.escape(match["term"]) + '</mark>'
        )
        cursor = end
    parts.append(html.escape(source[cursor:]))
    return "<div style='line-height:2.0; white-space:pre-wrap;'>" + "".join(parts) + "</div>"


if analyze_button:
    if not text_to_analyze.strip():
        st.info("Please enter some text or upload a non-empty .txt file first.")
    else:
        try:
            with st.spinner("Analyzing text..."):
                sentence_results = analyze_text(text_to_analyze)
                medical_matches = extract_medical_terms(text_to_analyze)

            phrase_rows = []
            pos_rows = []
            for result in sentence_results:
                for word, tag in result["tagged_tokens"]:
                    pos_rows.append(
                        {"Sentence": result["sentence"], "Token": word, "POS tag": tag}
                    )
                for chunk in result["chunks"]:
                    phrase_rows.append(
                        {
                            "category": chunk["label"],
                            "text": chunk["phrase"],
                            "sentence": result["sentence"],
                        }
                    )

            medical_rows = []
            for match in medical_matches:
                sentence = next(
                    (
                        result["sentence"]
                        for result in sentence_results
                        if match["start"] >= text_to_analyze.find(result["sentence"])
                        and match["start"] < text_to_analyze.find(result["sentence"]) + len(result["sentence"])
                    ),
                    "",
                )
                medical_rows.append(
                    {
                        "category": match["category"],
                        "term": match["term"],
                        "sentence": sentence,
                    }
                )

            token_count = sum(len(result["tagged_tokens"]) for result in sentence_results)
            st.subheader("Analysis overview")
            metric_cols = st.columns(4)
            metric_cols[0].metric("Sentences", len(sentence_results))
            metric_cols[1].metric("Tokens", token_count)
            metric_cols[2].metric("Phrase chunks", len(phrase_rows))
            metric_cols[3].metric("Medical terms", len(medical_matches))

            st.subheader("Medical terms highlighted in the text")
            if medical_matches:
                st.markdown(make_highlighted_text(text_to_analyze, medical_matches), unsafe_allow_html=True)
                category_counts = Counter(match["category"] for match in medical_matches)
                count_cols = st.columns(len(MEDICAL_TERMS))
                for column, category in zip(count_cols, MEDICAL_TERMS):
                    column.metric(category, category_counts.get(category, 0))
                st.dataframe(medical_rows, use_container_width=True, hide_index=True)
            else:
                st.info(
                    "No terms from the built-in example dictionary were found. "
                    "This does not mean the text contains no medical information."
                )

            st.subheader("Phrase chunks")
            if phrase_rows:
                st.dataframe(phrase_rows, use_container_width=True, hide_index=True)
            else:
                st.info("No phrases matched the current chunking rules.")

            st.subheader("Part-of-Speech (POS) tags")
            st.dataframe(pos_rows, use_container_width=True, hide_index=True)

            with st.expander("View chunk tree for each sentence"):
                for index, result in enumerate(sentence_results, start=1):
                    st.markdown(f"**Sentence {index}:** {result['sentence']}")
                    st.code(result["tree"].pformat(margin=100), language="text")

            csv_data = make_csv(phrase_rows, medical_rows)
            st.download_button(
                "Download extracted results (CSV)",
                data=csv_data.encode("utf-8"),
                file_name="medical_text_analysis.csv",
                mime="text/csv",
                use_container_width=True,
            )

            report_lines = [
                "MEDICAL TEXT PROCESSING - EDUCATIONAL ANALYSIS",
                "=" * 55,
                "Notice: This is not a diagnostic or clinical decision-support tool.",
                "",
                "MEDICAL TERM MATCHES:",
            ]
            if medical_rows:
                report_lines.extend(
                    f"- {row['category']}: {row['term']}" for row in medical_rows
                )
            else:
                report_lines.append("- No built-in dictionary terms matched.")
            report_lines.extend(["", "PHRASE CHUNKS:"])
            if phrase_rows:
                report_lines.extend(
                    f"- {row['category']}: {row['text']}" for row in phrase_rows
                )
            else:
                report_lines.append("- No phrases matched.")
            st.download_button(
                "Download summary (TXT)",
                data="\n".join(report_lines).encode("utf-8"),
                file_name="medical_text_analysis_summary.txt",
                mime="text/plain",
                use_container_width=True,
            )

        except LookupError as error:
            st.error("An NLTK language resource is missing.")
            st.code(
                "python -m nltk.downloader punkt_tab averaged_perceptron_tagger_eng",
                language="powershell",
            )
            st.caption(str(error))
        except ValueError as error:
            st.error(str(error))
