import argparse
import sys
import questionary
from src.config import load_config
from src.api.lrclib import search_track, get_lyrics
from src.nlp.processor import NLPProcessor
from src.translation.service import Translator
from src.anki.generator import AnkiGenerator

def main() -> int:
    parser = argparse.ArgumentParser(description="LyrAnki: Lyrics to Anki Flashcards")
    parser.add_argument("--config", default="config.example.yml", help="Path to config file")
    args = parser.parse_args()

    try:
        config = load_config(args.config)
    except FileNotFoundError:
        print(f"Error: Config file '{args.config}' not found.")
        return 1

    # 1. Search Mechanism
    query = questionary.text("Search for track or artist:").ask()
    if not query:
        return 0
        
    print("Searching...")
    results = search_track(query)
    
    if not results:
        print("No tracks found.")
        return 0

    # 2. Selection Mechanism
    choices = [f"{r['trackName']} - {r['artistName']}" for r in results]
    selected_choice = questionary.select("Select the correct track:", choices=choices).ask()
    if not selected_choice:
        return 0
    
    selected_track = next(r for r in results if f"{r['trackName']} - {r['artistName']}" == selected_choice)
    print("Fetching lyrics...")
    lyrics = get_lyrics(selected_track['id'])
    
    if not lyrics:
        print("No lyrics found for this track.")
        return 1

    # 3. NLP Processing
    print("Processing lyrics...")
    nlp = NLPProcessor(config['nlp'])
    processed_lines = list(nlp.process_lyrics(lyrics))

    # 4. Translation
    print("Translating...")
    translator = Translator(config['language'])
    vocab_items = []
    
    anki_config = config.get('anki', {})
    card_type = anki_config.get('card_type', 'word')
    
    if card_type == 'phrase':
        for line in processed_lines:
            translated_line = translator.translate_sentence(line.text)
            vocab_items.append({
                "lemma": line.text,
                "translation": translated_line,
                "pos": "Phrase",
                "context_target": line.text,
                "context_native": translated_line
            })
    else:
        from collections import Counter
        lemma_counter = Counter()
        first_occurrence = {}
        
        for line in processed_lines:
            translated_line = None # lazy translation
            for token in line.target_tokens:
                lemma_counter[token.lemma] += 1
                if token.lemma not in first_occurrence:
                    if translated_line is None:
                        translated_line = translator.translate_sentence(line.text)
                    first_occurrence[token.lemma] = {
                        "pos": token.pos,
                        "context_target": line.text,
                        "context_native": translated_line
                    }
                    
        min_freq = anki_config.get('min_frequency', 1)
        max_cards = anki_config.get('max_cards', 9999)
        
        # Filter and sort
        sorted_lemmas = [
            lemma for lemma, count in lemma_counter.most_common()
            if count >= min_freq
        ][:max_cards]
        
        for lemma in sorted_lemmas:
            translated_word = translator.translate_word(lemma)
            vocab_items.append({
                "lemma": lemma,
                "translation": translated_word,
                "pos": first_occurrence[lemma]["pos"],
                "context_target": first_occurrence[lemma]["context_target"],
                "context_native": first_occurrence[lemma]["context_native"]
            })

    # 5. Anki Generation
    print("Generating Anki deck...")
    generator = AnkiGenerator(config['anki'])
    generator.build_deck(vocab_items)
    
    filename = f"{selected_track['trackName'].replace(' ', '_')}.apkg"
    generator.export(filename)
    
    print(f"Success! Anki deck generated: {filename}")
    return 0
