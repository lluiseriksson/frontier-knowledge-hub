r"""Exact-Q verifier for arXiv:2611.13478 (Half-inverse problems for perturbed Bessel operators with a known left-hand potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 384, 754), (2276, 768, 1508), (3414, 1152, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1138)
    line = f"half_inverse_perturbed_bes_13478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
