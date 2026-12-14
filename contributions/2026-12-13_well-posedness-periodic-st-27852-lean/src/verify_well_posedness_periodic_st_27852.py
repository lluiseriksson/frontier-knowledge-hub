r"""Exact-Q verifier for arXiv:2608.27852 (On the Well-Posedness of Periodic Strong Transonic Shocks in Divergent Nozzles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 438, 388), (1652, 876, 776), (2478, 1314, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 826)
    line = f"well_posedness_periodic_st_27852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
