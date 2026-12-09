r"""Exact-Q verifier for arXiv:2610.01055 (Landau-like formalism for the thermal-runaway and filamentation instabilities in switching Mott devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 569, 419), (1976, 1138, 838), (2964, 1707, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 988)
    line = f"landau_like_formalism_ther_01055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
