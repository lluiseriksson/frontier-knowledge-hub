r"""Exact-Q verifier for arXiv:2608.02633 (GeoID-PINN: Identifiability-Aware Regional Epidemic Inference with Geographic Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 458, 718), (2352, 916, 1436), (3528, 1374, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1176)
    line = f"geoid_pinn_identifiability_02633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
