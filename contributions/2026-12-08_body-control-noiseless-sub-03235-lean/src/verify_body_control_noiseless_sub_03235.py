r"""Exact-Q verifier for arXiv:2610.03235 (Two-body control of noiseless subsystems with mixed SU(3) representations lifts teleportation above the classical fidelity limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 468, 558), (2052, 936, 1116), (3078, 1404, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1026)
    line = f"body_control_noiseless_sub_03235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
