"""Optional terminal version of the Medical Text Processing project."""

from pathlib import Path

from chunker import analyze_text
from medical_terms import extract_medical_terms


def get_input_text() -> str:
    print("\nMEDICAL TEXT PROCESSING")
    print("1. Enter text manually")
    print("2. Load text from a .txt file")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        return input("\nEnter a paragraph: ").strip()
    if choice == "2":
        file_path = Path(input("Enter the .txt file path: ").strip().strip('"'))
        if not file_path.is_file():
            raise FileNotFoundError(f"Could not find: {file_path}")
        return file_path.read_text(encoding="utf-8")
    raise ValueError("Invalid choice. Please choose 1 or 2.")


def main() -> None:
    text = get_input_text()
    results = analyze_text(text)

    print("\nMEDICAL TERM MATCHES")
    matches = extract_medical_terms(text)
    if matches:
        for item in matches:
            print(f"{item['category']}: {item['term']}")
    else:
        print("No built-in dictionary terms matched.")

    for number, result in enumerate(results, start=1):
        print("\n" + "=" * 65)
        print(f"SENTENCE {number}: {result['sentence']}")
        print("POS TAGS:")
        print(", ".join(f"{word}/{tag}" for word, tag in result["tagged_tokens"]))
        print("CHUNK TREE:")
        print(result["tree"].pformat(margin=100))
        print("PHRASES:")
        for chunk in result["chunks"]:
            print(f"{chunk['label']}: {chunk['phrase']}")

    print("\nEducational text analysis only; not a medical diagnosis.")


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, ValueError) as error:
        print(f"\nInput error: {error}")
    except LookupError:
        print("\nMissing NLTK resources. Run:")
        print("python -m nltk.downloader punkt_tab averaged_perceptron_tagger_eng")
