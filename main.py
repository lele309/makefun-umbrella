from pathlib import Path

dramatic_hat_line = "I handled a hundred drizzles, then one gust flipped me inside out and introduced my ribs to a lamppost — I am retiring as a very dramatic hat."
dramatic_hat_path = Path("/output/entry.txt")
dramatic_hat_path.parent.mkdir(parents=True, exist_ok=True)
dramatic_hat_path.write_text(dramatic_hat_line.strip())
