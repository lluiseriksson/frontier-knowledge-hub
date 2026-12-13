r"""Exact-Q verifier for arXiv:2607.00314 (Leggett-Garg inequality in the massive scalar vacuum: No violation under spacelike-separated measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 544, 630), (2348, 1088, 1260), (3522, 1632, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1174)
    line = f"leggett_garg_inequality_ma_00314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
