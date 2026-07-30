from deep_translator import GoogleTranslator

class Translator:
    def __init__(self, config: dict):
        self.source = config['source_code']
        self.target = config['target_code']
        # deep-translator uses 'en' for English, 'ja' for Japanese, etc.
        self.translator = GoogleTranslator(source=self.target, target=self.source)

    def translate_sentence(self, sentence: str) -> str:
        # Avoid attempting to translate empty strings
        if not sentence or not sentence.strip():
            return sentence
        return self.translator.translate(sentence)

    def translate_word(self, word: str) -> str:
        if not word or not word.strip():
            return word
        return self.translator.translate(word)
