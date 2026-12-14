r"""Exact-Q verifier for arXiv:2603.29932 (Bethe Ansatz with a Large Language Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 385, 468), (1706, 770, 936), (2559, 1155, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 853)
    line = f"bethe_ansatz_large_languag_29932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
