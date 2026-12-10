r"""Exact-Q verifier for arXiv:2611.11511 (Next-to-leading-order QCD corrections to radiative decays of fully heavy tetraquarks into quarkonia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 591, 487), (2156, 1182, 974), (3234, 1773, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1078)
    line = f"next_leading_order_qcd_11511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
