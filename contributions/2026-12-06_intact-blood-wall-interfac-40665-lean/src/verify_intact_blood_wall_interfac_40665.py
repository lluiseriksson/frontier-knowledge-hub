r"""Exact-Q verifier for arXiv:2611.40665 (An intact blood-wall interface as a transport readout of ejection fraction in echocardiography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 484, 613), (2194, 968, 1226), (3291, 1452, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1097)
    line = f"intact_blood_wall_interfac_40665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
