def get_user_transcript():
    print("Enter transcript below. Type END when done:\n")
    lines = []
    while True:
        text = input()
        if text.strip().upper() == "END":
            break
        lines.append(text)
    return "\n".join(lines)
