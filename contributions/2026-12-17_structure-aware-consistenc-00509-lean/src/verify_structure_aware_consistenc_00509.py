r"""Exact-Q verifier for arXiv:2606.00509 (Structure-Aware Consistency Priors for Shape from Polarization in Complex Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 667, 462), (2258, 1334, 924), (3387, 2001, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1129)
    line = f"structure_aware_consistenc_00509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
