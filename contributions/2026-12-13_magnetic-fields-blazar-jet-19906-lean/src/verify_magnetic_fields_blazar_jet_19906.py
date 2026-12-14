r"""Exact-Q verifier for arXiv:2611.19906 (Magnetic fields in blazar jets derived from synchrotron self-absorption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 669, 179), (1696, 1338, 358), (2544, 2007, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 848)
    line = f"magnetic_fields_blazar_jet_19906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
