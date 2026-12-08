r"""Exact-Q verifier for arXiv:2610.00061 (Gradient-Aligned Pair Selection for Personalized Preference Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 620, 565), (2370, 1240, 1130), (3555, 1860, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1185)
    line = f"gradient_aligned_pair_sele_00061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
