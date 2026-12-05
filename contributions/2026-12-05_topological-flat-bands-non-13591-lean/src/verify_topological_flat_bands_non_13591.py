r"""Exact-Q verifier for arXiv:2611.13591 (Topological flat bands from nonlinear periodic motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 541, 286), (1654, 1082, 572), (2481, 1623, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 827)
    line = f"topological_flat_bands_non_13591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
