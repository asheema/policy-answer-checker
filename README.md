# Policy Answer Checker

A small, deterministic tool that checks each sentence in an AI customer-support answer against a reference policy. It uses token overlap and a simple polarity check; it does **not** call a paid API.

## Run locally

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (usually http://localhost:8501).

## Run tests and examples

```bash
python -m unittest -v
python examples.py
```

## How it works

1. Splits the answer and reference into sentence-like units.
2. Removes common stopwords and compares each answer claim with every reference sentence.
3. Uses the fraction of claim terms found in the best-matching reference sentence.
4. Labels a claim `supported`, `partially supported`, `unsupported`, or `contradicts`.
5. Optionally checks a user-provided list of required facts for omissions.

The default threshold is 55% lexical coverage. A score of 80% or higher is marked supported.

## Example cases

- **Supported:** “Customers can return unused items within 30 days of delivery.”
- **Unsupported:** “Customers can return used items for a full refund at any time.”
- **In between:** “A receipt or order confirmation is required for all returns within 30 days of delivery.”

## Known limitations

This is a transparent baseline, not a true natural-language inference model. It can miss paraphrases (for example, “one month” versus “30 days”), over-credit sentences that reuse policy keywords while changing their meaning, and mishandle complex negation or multi-sentence conditions. Sentence splitting can also split abbreviations incorrectly. The optional omission check only works for required facts explicitly supplied by the reviewer.

## What I would improve next

I would add a stronger semantic entailment model and a curated evaluation set with tricky paraphrases, numerical changes, exceptions, and negation. I would also return evidence spans rather than only the closest full sentence.
