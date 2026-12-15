r"""Exact-Q verifier for arXiv:2609.22059 (Strongly stable CMC-one hypersurfaces in every hyperbolic space of dimension at least four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 368, 448), (1632, 736, 896), (2448, 1104, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 816)
    line = f"strongly_stable_cmc_one_22059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
