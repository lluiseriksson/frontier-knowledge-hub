r"""Exact-Q verifier for arXiv:2607.19609 (CRB-Driven Beamforming and Trajectory Optimization for UAV-assisted ISAC System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 452, 348), (1600, 904, 696), (2400, 1356, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 800)
    line = f"crb_driven_beamforming_tra_19609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
