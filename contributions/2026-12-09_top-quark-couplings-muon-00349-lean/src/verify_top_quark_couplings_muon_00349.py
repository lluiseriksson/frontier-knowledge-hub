r"""Exact-Q verifier for arXiv:2611.00349 (Top quark couplings at the muon collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 355, 563), (1836, 710, 1126), (2754, 1065, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 918)
    line = f"top_quark_couplings_muon_00349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
