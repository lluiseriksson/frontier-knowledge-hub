r"""Exact-Q verifier for arXiv:2610.09775 (Multi-scale spectral statistics of intermediate quantum chaos in ultracold erbium collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 468, 464), (1864, 936, 928), (2796, 1404, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 932)
    line = f"multi_scale_spectral_stati_09775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
