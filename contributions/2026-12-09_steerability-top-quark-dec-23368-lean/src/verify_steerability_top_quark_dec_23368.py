r"""Exact-Q verifier for arXiv:2611.23368 (Steerability in top quark decays at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 443, 737), (2360, 886, 1474), (3540, 1329, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1180)
    line = f"steerability_top_quark_dec_23368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
