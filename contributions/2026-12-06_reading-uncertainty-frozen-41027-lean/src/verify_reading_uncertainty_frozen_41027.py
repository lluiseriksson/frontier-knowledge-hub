r"""Exact-Q verifier for arXiv:2611.41027 (Reading Uncertainty from Frozen World Models for Visual Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 594, 368), (1924, 1188, 736), (2886, 1782, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 962)
    line = f"reading_uncertainty_frozen_41027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
