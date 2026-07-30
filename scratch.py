import spacy
try:
    nlp = spacy.load("ja_core_news_sm")
    doc = nlp("香水")
    for token in doc:
        print(token.text, token.lemma_, token.pos_, token.morph)
except Exception as e:
    print(e)
