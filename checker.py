"""Deterministic policy-claim checker. No external API required."""
from __future__ import annotations
import re
from dataclasses import asdict, dataclass
from typing import Iterable

STOPWORDS = {
    "a","an","the","and","or","but","if","then","is","are","was","were","be",
    "been","being","to","of","in","on","for","with","by","at","from","as",
    "it","this","that","these","those","we","you","your","our","can","may",
    "will","must","should","do","does","did","not","no","only","also"
}
NEGATIONS = {"not", "no", "never", "cannot", "can't", "won't", "isn't", "aren't"}

@dataclass
class ClaimResult:
    claim: str
    verdict: str
    evidence: str
    overlap: float

def split_claims(answer: str) -> list[str]:
    """Split prose into sentence-like claims, ignoring empty fragments."""
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+|\n+", answer.strip()) if p.strip()]

def tokens(text: str) -> set[str]:
    return {
        t for t in re.findall(r"[a-z0-9']+", text.lower())
        if t not in STOPWORDS and len(t) > 1
    }

def check_claims(reference: str, answer: str, threshold: float = 0.55) -> list[ClaimResult]:
    """Classify each answer sentence by best reference-sentence token coverage.

    This is a transparent lexical heuristic, not semantic entailment.
    """
    ref_sentences = split_claims(reference)
    results = []
    for claim in split_claims(answer):
        claim_tokens = tokens(claim)
        if not claim_tokens:
            results.append(ClaimResult(claim, "unsupported", "No factual terms found.", 0.0))
            continue
        best_score, best_evidence, best_tokens = 0.0, "", set()
        for sentence in ref_sentences:
            evidence_tokens = tokens(sentence)
            if not evidence_tokens:
                continue
            score = len(claim_tokens & evidence_tokens) / len(claim_tokens)
            if score > best_score:
                best_score, best_evidence, best_tokens = score, sentence, evidence_tokens

        # Similar wording with opposite polarity is a likely contradiction.
        claim_neg = bool(re.search(r"\b(?:not|no|never|cannot|can't|won't|isn't|aren't)\b", claim.lower()))
        evidence_neg = bool(re.search(r"\b(?:not|no|never|cannot|can't|won't|isn't|aren't)\b", best_evidence.lower()))
        if best_score >= threshold and claim_neg != evidence_neg:
            verdict = "contradicts"
        elif best_score >= 0.80:
            verdict = "supported"
        elif best_score >= threshold:
            verdict = "partially supported"
        else:
            verdict = "unsupported"
        results.append(ClaimResult(claim, verdict, best_evidence or "No close reference sentence found.", round(best_score, 2)))
    return results

def find_omissions(reference: str, required_facts: Iterable[str], answer: str) -> list[str]:
    """Optional stretch: list user-specified required facts absent from answer."""
    answer_tokens = tokens(answer)
    return [fact for fact in required_facts if tokens(fact) and not (tokens(fact) <= answer_tokens)]

def result_as_dicts(results: list[ClaimResult]) -> list[dict]:
    return [asdict(r) for r in results]
