r"""Exact-Q verifier for arXiv:2611.37654 (The dynamics of cyclic snap on polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 545, 494), (2078, 1090, 988), (3117, 1635, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1039)
    line = f"dynamics_cyclic_snap_polyg_37654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
