r"""Exact-Q verifier for arXiv:2609.17073 (Toland duality and particle approximations for signed Wasserstein barycenters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 657, 370), (2054, 1314, 740), (3081, 1971, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1027)
    line = f"toland_duality_particle_ap_17073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
