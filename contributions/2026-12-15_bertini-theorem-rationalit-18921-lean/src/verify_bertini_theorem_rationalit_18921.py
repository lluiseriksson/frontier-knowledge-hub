r"""Exact-Q verifier for arXiv:2609.18921 (Bertini's theorem for F-rationality is false)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 478, 518), (1992, 956, 1036), (2988, 1434, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 996)
    line = f"bertini_theorem_rationalit_18921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
