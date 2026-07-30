import spacy
import re
from dataclasses import dataclass
from typing import List, Generator

@dataclass
class TokenData:
    text: str
    lemma: str
    pos: str

@dataclass
class ProcessedLine:
    text: str
    target_tokens: List[TokenData]

class NLPProcessor:
    def __init__(self, config: dict):
        self.config = config
        self.nlp = spacy.load(config['spacy_model'])
        self.included_pos = set(config.get('included_pos', []))
        self.ignore_words = set(config.get('ignore_words', []))

    def process_lyrics(self, lyrics: str) -> Generator[ProcessedLine, None, None]:
        # Clean lyrics to remove timestamps if synced
        lines = [re.sub(r'\[\d+:\d+\.\d+\]', '', line).strip() for line in lyrics.split('\n')]
        
        for line in lines:
            if not line:
                continue
                
            doc = self.nlp(line)
            tokens = []
            for token in doc:
                if (token.pos_ in self.included_pos and 
                    token.lemma_ not in self.ignore_words and 
                    not token.is_punct and 
                    not token.is_space):
                    tokens.append(TokenData(
                        text=token.text,
                        lemma=token.lemma_,
                        pos=token.pos_
                    ))
                    
            if tokens:
                yield ProcessedLine(text=line, target_tokens=tokens)
