# LyrAnki
<img width="600" height=auto alt="lryanki_banner_white_rounded" src="https://github.com/user-attachments/assets/e30d9ebf-ca01-451a-89cc-2147998a8d6e" />



A command-line tool that generates Anki flashcards automatically from song lyrics. It handles searching for lyrics, parsing the text to extract vocabulary or phrases, translating them, and compiling an Anki deck (`.apkg`), all configured via a simple YAML file.

![CLI Search Interface](assets/terminal_search_screenshot.png)

## Features

- **Interactive Search**: Search for tracks and artists directly in your terminal.
- **Language Agnostic**: Works with over 70 languages supported by spaCy and Google Translate.
- **Deep Customization**: Filter flashcards by part of speech, minimum word frequency, or explicitly ignore common words.
- **Card Formats**: Generate flashcards for individual vocabulary words or full phrases.
- **Furigana Support**: Native support for adding furigana to Japanese text.

## Setup

1. **Clone the repository and set up a virtual environment**
   ```bash
   git clone https://github.com/yourusername/LyrAnki.git
   cd LyrAnki
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install your target language model**
   You need to install the `spaCy` model for the language you intend to learn. For example:
   <details>
   <summary>Language Model Examples</summary>
   
   - **Japanese**: `python -m spacy download ja_core_news_sm`
   - **Spanish**: `python -m spacy download es_core_news_sm`
   - **French**: `python -m spacy download fr_core_news_sm`
   - **German**: `python -m spacy download de_core_news_sm`
   
   *Check the [spaCy models directory](https://spacy.io/models) for a full list of supported languages.*
   </details>

## Configuration

The application behavior is driven entirely by your configuration file. Copy `config.example.yml` to `config.yml` and adjust the settings.

<details>
<summary>Example: Japanese Configuration</summary>

```yaml
language:
  target_code: "ja"
  source_code: "en"

nlp:
  spacy_model: "ja_core_news_sm"
  included_pos:
    - NOUN
    - VERB
    - ADJ
    - ADV
  ignore_words:
    - "こと"
    - "もの"

translation:
  provider: "google"

anki:
  deck_name: "LyrAnki - Japanese Vocab"
  deck_id: 2059400110
  model_name: "LyrAnki Vocab"
  model_id: 1607392319
  card_type: "word"
  furigana: true
  tags:
    - "LyrAnki"
  min_frequency: 2
  max_cards: 50
```
</details>

<details>
<summary>Example: Spanish Configuration</summary>

```yaml
language:
  target_code: "es"
  source_code: "en"

nlp:
  spacy_model: "es_core_news_sm"
  included_pos:
    - NOUN
    - VERB
    - ADJ
  ignore_words:
    - "ser"
    - "estar"

translation:
  provider: "google"

anki:
  deck_name: "LyrAnki - Spanish Phrases"
  deck_id: 2059400111
  model_name: "LyrAnki Phrases"
  model_id: 1607392320
  card_type: "phrase"
  furigana: false
  tags:
    - "LyrAnki"
```
</details>

## Usage

Run the tool by pointing it to your configuration file:

```bash
python main.py --config config.yml
```

Follow the interactive prompts to search for a song, select the correct track, and generate the deck. Once complete, a `.apkg` file will be created in your directory.

![Anki Deck Preview](assets/anki_preview_screenshot.png)

Simply double-click the generated `.apkg` file to import it into Anki.

## Project Structure

- `src/cli.py`: Entry point and pipeline coordination.
- `src/api/lrclib.py`: Handles fetching synced and unsynced lyrics.
- `src/nlp/processor.py`: spaCy integration for tokenization, lemmatization, and POS tagging.
- `src/translation/service.py`: Wrapper around `deep-translator` for contextual translation.
- `src/anki/generator.py`: Deck compilation and formatting.

## License
MIT
