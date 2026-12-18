def get_array(input_path):
    # if input_path is not None:
    #     try:
    #         with open(input_path, encoding="utf-8-sig") as handle:
    #             text = handle.read()
    #     except OSError:
    #         raise ValueError("Файл не открывается")
    # else:
    lines = []
    while True:
        try:
            line = input()
            if not line.strip(): 
                break
            lines.append(line)
        except EOFError:
            break
    text = " ".join(lines)

    text = text.replace(",","")
    word = text.split()
    try:
        numbers = [int(w) for w in word]
    except ValueError:
        raise ValueError("В данных есть не целые числа")
        
    return numbers