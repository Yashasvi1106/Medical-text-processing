"""Sentence tokenization, POS tagging, and rule-based phrase chunking."""

from nltk import RegexpParser, pos_tag, sent_tokenize, word_tokenize

# These rules match simple phrase patterns from POS tags.
# They are intentionally small and educational, not a complete grammar.
GRAMMAR = r"""
    NP:   {<DT>?<JJ.*>*<NN.*>+}
    PP:   {<IN><NP>}
    VP:   {<MD>?<RB.*>*<VB.*><RB.*>*<VB.*>*<RB.*>*}
    ADJP: {<RB.*>?<JJ.*>}
"""

CHUNK_PARSER = RegexpParser(GRAMMAR)


def analyze_text(text: str) -> list[dict]:
    """Return sentence-level POS tags, chunk trees, and detected phrases.

    Required NLTK resources (download once in the project environment):
      punkt_tab
      averaged_perceptron_tagger_eng
    """
    if not text or not text.strip():
        raise ValueError("Please enter some text or upload a non-empty text file.")

    results = []
    sentences = sent_tokenize(text)

    for sentence in sentences:
        tokens = word_tokenize(sentence)
        tagged_tokens = pos_tag(tokens)
        tree = CHUNK_PARSER.parse(tagged_tokens)

        # Include nested chunks. A PP such as "in the clinic" can contain
        # an NP such as "the clinic"; both are useful to display.
        chunks = []
        for subtree in tree.subtrees():
            if subtree is tree:
                continue
            phrase_text = " ".join(word for word, _tag in subtree.leaves())
            chunks.append({"label": subtree.label(), "phrase": phrase_text})

        results.append(
            {
                "sentence": sentence,
                "tagged_tokens": tagged_tokens,
                "tree": tree,
                "chunks": chunks,
            }
        )

    return results
