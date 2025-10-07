from typing import List, Tuple
import re

def parse_input(line: str) -> Tuple[List[int], int]:
    # example: "Candidates=[2,3,6,7]  T=7"
    m_list = re.search(r'\[(.*?)\]', line)
    if not m_list:
        raise ValueError("Invalid format: candidate list is missing")
    nums = m_list.group(1)
    candidates = [int(x.strip()) for x in nums.split(",") if x.strip()] if nums.strip() else []

    m_t = re.search(r'T\s*=\s*(-?\d+)', line)
    if not m_t:
        raise ValueError("Invalid format")
    T = int(m_t.group(1))
    return candidates, T

def combination_sum(candidates: List[int], T: int) -> List[List[int]]:
    C = sorted(set(candidates))         # dedup + orden
    res, path = [], []

    def dfs(i: int, s: int):
        if s == T:
            res.append(path.copy()); return
        if i == len(C) or s > T:
            return
        # tomar C[i]
        path.append(C[i])
        dfs(i, s + C[i])
        path.pop()
        # saltar C[i]
        dfs(i + 1, s)

    if T >= 0:
        dfs(0, 0)
    return res

# Usage Example
print(combination_sum([2,3,6,7], 7)) 
print(combination_sum([2,3,5], 8)) 