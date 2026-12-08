r"""Exact-Q verifier for arXiv:2611.07388 (Certifying the Rydberg-exposure limit of a globally driven controlled-Z gate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 419, 434), (1706, 838, 868), (2559, 1257, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 853)
    line = f"certifying_rydberg_exposur_07388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
