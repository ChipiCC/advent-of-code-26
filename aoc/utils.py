
import numbers

INPUTS_PATH = "./inputs"
def process_input(input_file: str) -> list[str]:
    lines = []
    with open(f"{INPUTS_PATH}/{input_file}", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            lines.append(line)
    return lines