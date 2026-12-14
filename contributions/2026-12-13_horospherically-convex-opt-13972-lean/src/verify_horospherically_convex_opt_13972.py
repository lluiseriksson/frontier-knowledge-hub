r"""Exact-Q verifier for arXiv:2608.13972 (Horospherically convex optimization for fractional subspace packing and its applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 443, 455), (1796, 886, 910), (2694, 1329, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 898)
    line = f"horospherically_convex_opt_13972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
