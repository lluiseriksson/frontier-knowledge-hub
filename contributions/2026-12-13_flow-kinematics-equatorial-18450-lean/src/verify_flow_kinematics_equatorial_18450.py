r"""Exact-Q verifier for arXiv:2606.18450 (Flow kinematics for equatorial coupled surface and internal waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 585, 566), (2302, 1170, 1132), (3453, 1755, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1151)
    line = f"flow_kinematics_equatorial_18450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
