import streamlit as st
from checker import check_claims, find_omissions

st.set_page_config(page_title="Policy Answer Checker", page_icon="🔎", layout="wide")
st.title("🔎 Policy Answer Checker")
st.caption("A small, explainable checker for claims in AI-generated customer support answers.")

with st.sidebar:
    st.header("Reference document")
    uploaded = st.file_uploader("Upload a plain-text policy (.txt)", type=["txt"])
    default_reference = (
        "Customers may return unused items within 30 days of delivery. "
        "A receipt or order confirmation is required for all returns. "
        "Refunds are issued to the original payment method within 5 business days "
        "after the returned item is received. Shipping fees are non-refundable."
    )
    reference = uploaded.getvalue().decode("utf-8", errors="replace") if uploaded else st.text_area(
        "Or paste policy text", value=default_reference, height=220
    )

st.subheader("AI-generated answer")
answer = st.text_area(
    "Paste the answer to check",
    value="You can return unused items within 30 days of delivery with your order confirmation. "
          "Refunds are sent to your original payment method within 5 business days after we receive the item. "
          "We also refund shipping fees.",
    height=150,
)
required = st.text_area("Required facts to check for omissions (optional; one per line)", height=80,
                        placeholder="Shipping fees are non-refundable")
if st.button("Check answer", type="primary", use_container_width=True):
    if not reference.strip() or not answer.strip():
        st.warning("Please provide both a reference document and an answer.")
    else:
        results = check_claims(reference, answer)
        counts = {v: sum(r.verdict == v for r in results) for v in
                  ["supported", "partially supported", "unsupported", "contradicts"]}
        cols = st.columns(4)
        for col, label in zip(cols, counts):
            col.metric(label.title(), counts[label])
        st.subheader("Claim-by-claim results")
        for i, item in enumerate(results, 1):
            with st.container(border=True):
                st.markdown(f"**{i}. {item.verdict.upper()}** · lexical match {item.overlap:.0%}")
                st.write(item.claim)
                st.caption("Closest reference sentence: " + item.evidence)
        facts = [x.strip() for x in required.splitlines() if x.strip()]
        if facts:
            missing = find_omissions(reference, facts, answer)
            st.subheader("Required facts omitted")
            if missing:
                for fact in missing:
                    st.warning(fact)
            else:
                st.success("All listed required facts appear in the answer.")
        st.info("Heuristic warning: matching words do not prove meaning. Review borderline or high-impact claims manually.")
