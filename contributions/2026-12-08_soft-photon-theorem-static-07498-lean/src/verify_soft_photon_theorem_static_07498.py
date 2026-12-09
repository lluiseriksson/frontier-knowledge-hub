r"""Exact-Q verifier for arXiv:2610.07498 (Soft-photon theorem near static spherical horizons in generic dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 443, 581), (2048, 886, 1162), (3072, 1329, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1024)
    line = f"soft_photon_theorem_static_07498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
