def start(words: list):
    index = 0
    perms = []
    length = len(words)
    while index < length:
        combination = [words[index]]
        inner_index = index + 1
        while inner_index != index:
            combination.append(words[inner_index])
            if length - inner_index == 1:
                inner_index = 0
            elif inner_index < length:
                inner_index += 1
            else:
                inner_index -= 1


        c = "".join(combination)
        perms.append(c)
        index += 1
        print(c)
    return perms


words = ["ab", "cd", "ef"]
if __name__ == "__main__":
    start(words)
