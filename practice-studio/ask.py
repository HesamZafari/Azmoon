import sys
from datetime import datetime
from pathlib import Path

import gapgpt


ROOT = Path(__file__).resolve().parent
QUESTION = ROOT / "question" / "question.md"
ANSWERS = ROOT / "answer"


def main():
    try:
        question = QUESTION.read_text(encoding="utf-8-sig").strip()
        if not question:
            print("Write your practice question in practice-studio/question/question.md.", file=sys.stderr)
            return 1
        prompt = (
            "Help with this authorized practice exercise. Answer in the question's language. "
            "Explain the solution and how to verify it. Use Markdown.\n\n"
            + question
        )
        reply = gapgpt.generate(prompt)
        ANSWERS.mkdir(exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        destination = ANSWERS / f"answer-{stamp}.md"
        with destination.open("x", encoding="utf-8") as file:
            file.write("# پاسخ تمرینی تولیدشده با GapGPT\n\n" + reply + "\n")
        print(f"Saved: {destination.relative_to(ROOT.parent).as_posix()}")
        return 0
    except gapgpt.GapGPTError as error:
        print(error, file=sys.stderr)
    except KeyboardInterrupt:
        print("Request cancelled.", file=sys.stderr)
        return 130
    except (OSError, UnicodeError) as error:
        print(f"Could not read the question or save the answer: {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
