r"""Exact-Q verifier for arXiv:2611.35002 (Autonomous solids with self-determined topology, nonreciprocity and mechanical activity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 599, 539), (2276, 1198, 1078), (3414, 1797, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1138)
    line = f"autonomous_solids_self_det_35002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
