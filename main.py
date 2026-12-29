# One-line umbrella broke in the rain excuse: exactly 137 chars, 1 line, no trailing newline
from pathlib import Path; TEXT = 'I survived a hundred drizzles for you, but that sideways gust outside your meeting was above my pay grade, so I resigned into the puddle.'; Path('/output').mkdir(parents=True, exist_ok=True); Path('/output/entry.txt').write_text(TEXT, encoding='utf-8'); print(TEXT)
