# https://leetcode.com/problems/simplify-path/

# /kanhaiya//singh/../helo/./.../yello


class Solution:
    def simplifyPath(self, path: str) -> str:
        parts, part = [], ["/"]
        if path[-1] != "/":
            path = path + "/"
        length = len(path)
        i = 1
        while i < length:
            char = path[i]
            if char == "/":
                if path[i - 1] == "/":
                    i += 1
                    continue
                elif len(part) > 1:
                    name = "".join(part)
                    if name == "/..":
                        if len(parts) != 0:
                            parts.pop()
                    elif name != "/.":
                        parts.append(name)
                    part.clear()
                    part.append(char)
            else:
                part.append(char)
            i += 1
        return "".join(parts) if len(parts) != 0 else "/"


path = "/kanhaiya//singh/../helo/./.../yello"
# path = "/../"
if __name__ == "__main__":
    sol = Solution()
    print(sol.simplifyPath(path))
