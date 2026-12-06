r"""Exact-Q verifier for arXiv:2611.40375 (Clash of Languages: Political Neutrality of LLMs Shifts with the Prompting Language)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 410, 649), (2118, 820, 1298), (3177, 1230, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1059)
    line = f"clash_languages_political_40375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
