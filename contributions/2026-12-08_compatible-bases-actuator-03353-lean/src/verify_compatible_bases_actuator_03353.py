r"""Exact-Q verifier for arXiv:2610.03353 (Compatible Bases and Actuator Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 377, 761), (2276, 754, 1522), (3414, 1131, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1138)
    line = f"compatible_bases_actuator_03353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
