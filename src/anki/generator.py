import genanki
from typing import List, Dict

class AnkiGenerator:
    def __init__(self, config: dict):
        self.config = config
        self.model = self._create_model()
        self.deck = genanki.Deck(
            config['deck_id'],
            config['deck_name']
        )
        # Avoid generating duplicate notes
        self.seen_lemmas = set()
        
        self.use_furigana = config.get('furigana', False)
        if self.use_furigana:
            import pykakasi
            self.kks = pykakasi.kakasi()

    def _add_furigana(self, text: str) -> str:
        if not self.use_furigana:
            return text
        result = self.kks.convert(text)
        html = ""
        for item in result:
            orig = item['orig']
            hira = item['hira']
            if orig == hira or not orig.strip():
                html += orig
            else:
                html += f"<ruby>{orig}<rt>{hira}</rt></ruby>"
        return html

    def _create_model(self) -> genanki.Model:
        card_type = self.config.get('card_type', 'word')
        
        if card_type == 'phrase':
            templates = [
                {
                    'name': 'Phrase Card',
                    'qfmt': '<div style="text-align: center; font-size: 24px;"><h2>{{TargetWord}}</h2></div>',
                    'afmt': '{{FrontSide}}<hr id="answer"><div style="text-align: center; font-size: 20px;"><h3>{{Translation}}</h3></div>',
                }
            ]
        else:
            templates = [
                {
                    'name': 'Vocab Card',
                    'qfmt': '<div style="text-align: center;"><h2>{{TargetWord}}</h2><br>({{POS}})<br><br><i>{{ContextTarget}}</i></div>',
                    'afmt': '{{FrontSide}}<hr id="answer"><div style="text-align: center;"><h3>{{Translation}}</h3><br><i>{{ContextNative}}</i></div>',
                },
            ]
            
        return genanki.Model(
            self.config['model_id'],
            self.config['model_name'],
            fields=[
                {'name': 'TargetWord'},
                {'name': 'Translation'},
                {'name': 'POS'},
                {'name': 'ContextTarget'},
                {'name': 'ContextNative'},
            ],
            templates=templates
        )

    def build_deck(self, vocab_items: List[Dict]):
        for item in vocab_items:
            lemma = item['lemma']
            if lemma in self.seen_lemmas:
                continue
                
            self.seen_lemmas.add(lemma)
            
            target_word = self._add_furigana(lemma)
            context_target = self._add_furigana(item['context_target'])
            
            note = genanki.Note(
                model=self.model,
                fields=[
                    target_word,
                    item['translation'],
                    item['pos'],
                    context_target,
                    item['context_native']
                ],
                tags=self.config.get('tags', [])
            )
            self.deck.add_note(note)

    def export(self, filename: str):
        genanki.Package(self.deck).write_to_file(filename)
