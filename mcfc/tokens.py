def tokenize(content: str) -> list:
    tokens = []
    line_counter = 0
    for line in content.splitlines():
        line_counter += 1
        line = line.strip()
        if not line or line.startswith("#"):
            continue  # Skip empty lines and comments
        command, _, arguments = line.partition(" ")
        tokens.append((line_counter, command, arguments))
    return tokens