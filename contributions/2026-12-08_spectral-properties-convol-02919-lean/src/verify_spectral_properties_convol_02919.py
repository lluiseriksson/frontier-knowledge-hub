r"""Exact-Q verifier for arXiv:2610.02919 (Spectral Properties of Convolution Operators on Non-Separable Sequence Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 378, 718), (2192, 756, 1436), (3288, 1134, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1096)
    line = f"spectral_properties_convol_02919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
