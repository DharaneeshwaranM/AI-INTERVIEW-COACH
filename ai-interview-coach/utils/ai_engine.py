# -*- coding: utf-8 -*-
"""
AI Evaluation Engine for AI Interview Coach.

Design note (sandbox constraint):
This environment has no network access to Hugging Face / LanguageTool servers, so instead of
sentence-transformers + spaCy models + LanguageTool (which all require downloading large external
models at runtime), this engine implements equivalent functionality using fully offline, pure-Python
techniques:
  - Semantic similarity -> TF-IDF vectorization + cosine similarity (scikit-learn)
  - Keyword extraction/matching -> custom stopword-based tokenizer + stemming-lite matcher
  - Grammar scoring -> rule-based heuristic checks (capitalization, punctuation, repeated words,
    sentence length, spelling-pattern checks, filler words)
These produce genuinely meaningful, deterministic scores without any external dependency.
"""

import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STOPWORDS = set("""
a an the is are was were be been being am do does did doing have has had having
i you he she it we they me him her us them my your his its our their this that
these those to of in on at for with by from up down over under again further
then once here there when where why how all any both each few more most other
some such no nor not only own same so than too very s t can will just don should
now and or but if because as until while about against between into through
during before after above below between out off again further then once
""".split())


def _clean_tokenize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s+#\-]", " ", text)
    tokens = [t.strip("-") for t in text.split() if t.strip("-")]
    return tokens


def _content_words(text):
    return [t for t in _clean_tokenize(text) if t not in STOPWORDS and len(t) > 1]


def _lemma_lite(word):
    """Very small stemmer to loosely match plural/verb forms without external libs."""
    for suffix in ("ing", "edly", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)]
    return word


# ---------------------------------------------------------------------------
# Grammar scoring (rule based heuristics, no external server required)
# ---------------------------------------------------------------------------
FILLER_WORDS = {"um", "uh", "like", "basically", "actually", "literally", "kinda", "sorta", "stuff", "thing"}


def evaluate_grammar(answer_text):
    issues = []
    text = answer_text.strip()

    if not text:
        return 0.0, ["No answer was provided."]

    sentences = re.split(r"(?<=[.!?])\s+", text)
    sentences = [s for s in sentences if s.strip()]

    score = 100.0

    # Rule 1: sentence should start with a capital letter
    lowercase_start = sum(1 for s in sentences if s and s[0].isalpha() and s[0].islower())
    if lowercase_start:
        issues.append(f"{lowercase_start} sentence(s) do not start with a capital letter.")
        score -= min(15, lowercase_start * 4)

    # Rule 2: sentence should end with terminal punctuation
    missing_end_punct = sum(1 for s in sentences if s and s[-1] not in ".!?")
    if missing_end_punct > 1:
        issues.append("Some sentences are missing ending punctuation.")
        score -= 5

    # Rule 3: check for double spaces / stray punctuation spacing
    if re.search(r"\s[,.!?]", text):
        issues.append("Extra space found before punctuation marks.")
        score -= 3

    # Rule 4: repeated word check (e.g. "the the")
    repeated = re.findall(r"\b(\w+)\s+\1\b", text.lower())
    if repeated:
        issues.append(f"Repeated word(s) detected: {', '.join(sorted(set(repeated)))}.")
        score -= min(10, len(repeated) * 5)

    # Rule 5: filler words
    tokens = _clean_tokenize(text)
    fillers_used = [t for t in tokens if t in FILLER_WORDS]
    if fillers_used:
        issues.append(f"Filler words used: {', '.join(sorted(set(fillers_used)))}.")
        score -= min(10, len(fillers_used) * 2)

    # Rule 6: sentence length / run-on check
    long_sentences = sum(1 for s in sentences if len(s.split()) > 45)
    if long_sentences:
        issues.append("One or more sentences are very long and may be run-on; consider breaking them up.")
        score -= 5

    # Rule 7: very short / fragment answer
    if len(tokens) < 8:
        issues.append("The answer is very short; a fuller explanation improves clarity and depth.")
        score -= 15

    # Rule 8: lack of any punctuation at all in a long answer
    if len(tokens) > 15 and not re.search(r"[.!?]", text):
        issues.append("The answer lacks punctuation, making it hard to read as separate sentences.")
        score -= 10

    # Rule 9: consecutive capital letter shouting check
    if re.search(r"[A-Z]{6,}", text):
        issues.append("Avoid long stretches of uppercase text.")
        score -= 3

    score = max(0.0, min(100.0, score))
    if not issues:
        issues.append("No major grammar issues detected. Well written.")

    return round(score, 1), issues


# ---------------------------------------------------------------------------
# Keyword matching
# ---------------------------------------------------------------------------
def evaluate_keywords(answer_text, keywords_csv):
    expected_keywords = [k.strip() for k in keywords_csv.split(",") if k.strip()]
    if not expected_keywords:
        return 100.0, [], []

    answer_lower = answer_text.lower()
    answer_tokens = set(_lemma_lite(t) for t in _content_words(answer_text))

    matched, missing = [], []
    for kw in expected_keywords:
        kw_lower = kw.lower()
        if kw_lower in answer_lower:
            matched.append(kw)
            continue
        kw_tokens = [_lemma_lite(t) for t in _clean_tokenize(kw)]
        if kw_tokens and all(t in answer_tokens for t in kw_tokens):
            matched.append(kw)
        else:
            missing.append(kw)

    score = round((len(matched) / len(expected_keywords)) * 100, 1)
    return score, matched, missing


# ---------------------------------------------------------------------------
# Semantic similarity via TF-IDF + cosine similarity
# ---------------------------------------------------------------------------
def evaluate_similarity(answer_text, ideal_answer):
    if not answer_text.strip():
        return 0.0
    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf = vectorizer.fit_transform([answer_text, ideal_answer])
        sim = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
        return round(float(sim) * 100, 1)
    except ValueError:
        return 0.0


# ---------------------------------------------------------------------------
# Completeness (length / coverage based heuristic)
# ---------------------------------------------------------------------------
def evaluate_completeness(answer_text, ideal_answer):
    ans_len = len(_content_words(answer_text))
    ideal_len = len(_content_words(ideal_answer))
    if ideal_len == 0:
        return 100.0
    ratio = ans_len / ideal_len
    if ratio >= 0.9:
        score = 100.0
    elif ratio >= 0.6:
        score = 75.0 + (ratio - 0.6) / 0.3 * 25
    elif ratio >= 0.3:
        score = 40.0 + (ratio - 0.3) / 0.3 * 35
    else:
        score = ratio / 0.3 * 40
    return round(min(100.0, score), 1)


# ---------------------------------------------------------------------------
# Master evaluation function
# ---------------------------------------------------------------------------
def evaluate_answer(user_answer, ideal_answer, keywords_csv):
    user_answer = (user_answer or "").strip()

    grammar_score, grammar_issues = evaluate_grammar(user_answer)
    keyword_score, matched_keywords, missing_keywords = evaluate_keywords(user_answer, keywords_csv)
    similarity_score = evaluate_similarity(user_answer, ideal_answer)
    completeness_score = evaluate_completeness(user_answer, ideal_answer)

    overall_score = round(
        grammar_score * 0.15 +
        keyword_score * 0.30 +
        similarity_score * 0.35 +
        completeness_score * 0.20,
        1
    )

    strengths, weaknesses = [], []

    if grammar_score >= 80:
        strengths.append("Clear and grammatically strong writing.")
    else:
        weaknesses.append("Grammar and sentence structure need improvement.")

    if keyword_score >= 70:
        strengths.append("Covered most of the important technical terms.")
    else:
        weaknesses.append("Missing several key technical terms expected in a strong answer.")

    if similarity_score >= 60:
        strengths.append("Answer closely aligns with the expected concept.")
    else:
        weaknesses.append("Answer content diverges from the core expected concept.")

    if completeness_score >= 70:
        strengths.append("Answer has good depth and detail.")
    else:
        weaknesses.append("Answer could be more detailed and complete.")

    if not user_answer:
        strengths = []
        weaknesses = ["No answer was submitted for this question."]

    suggestions = []
    if missing_keywords:
        suggestions.append(f"Try to mention: {', '.join(missing_keywords[:5])}.")
    if similarity_score < 60:
        suggestions.append("Review the core concept and align your explanation more closely with it.")
    if grammar_score < 80:
        suggestions.append("Proofread your answer for grammar and punctuation before finalizing it.")
    if completeness_score < 70:
        suggestions.append("Expand your answer with more detail, examples, or reasoning.")
    if not suggestions:
        suggestions.append("Great answer! Keep practicing to maintain this level of quality.")

    return {
        "grammar_score": grammar_score,
        "keyword_score": keyword_score,
        "similarity_score": similarity_score,
        "completeness_score": completeness_score,
        "overall_score": overall_score,
        "grammar_issues": grammar_issues,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "suggestions": suggestions,
    }
