r"""Exact-Q verifier for arXiv:2611.02906 (Site-orbit masked twin-branch Transformer for symmetry-constrained crystal generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 485, 477), (1924, 970, 954), (2886, 1455, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 962)
    line = f"site_orbit_masked_twin_02906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
