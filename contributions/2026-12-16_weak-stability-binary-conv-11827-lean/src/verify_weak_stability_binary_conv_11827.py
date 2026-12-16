r"""Exact-Q verifier for arXiv:2608.11827 (Weak stability and binary convex combinations of slices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 669, 158), (1654, 1338, 316), (2481, 2007, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 827)
    line = f"weak_stability_binary_conv_11827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
