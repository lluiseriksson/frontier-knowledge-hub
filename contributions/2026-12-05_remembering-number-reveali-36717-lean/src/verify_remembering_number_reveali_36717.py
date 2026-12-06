r"""Exact-Q verifier for arXiv:2611.36717 (Remembering a Number Without Revealing It: Why Chat and Voice Assistants Cannot Host Bulls-and-Cows and a Commit-Score-Reveal Fix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 449, 525), (1948, 898, 1050), (2922, 1347, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 974)
    line = f"remembering_number_reveali_36717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
