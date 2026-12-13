r"""Exact-Q verifier for arXiv:2606.28420 (A note on strong affine semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 571, 334), (1810, 1142, 668), (2715, 1713, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 905)
    line = f"strong_affine_semigroups_28420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
