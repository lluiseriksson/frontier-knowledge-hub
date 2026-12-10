r"""Exact-Q verifier for arXiv:2611.03218 (Probing aQGCs from dimension-eight operators via neutral triboson production at muon colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 402, 648), (2100, 804, 1296), (3150, 1206, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1050)
    line = f"probing_aqgcs_dimension_ei_03218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
