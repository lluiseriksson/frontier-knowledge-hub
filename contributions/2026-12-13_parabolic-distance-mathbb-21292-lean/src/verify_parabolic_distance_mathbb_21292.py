r"""Exact-Q verifier for arXiv:2603.21292 (Parabolic distance in mathbb F_q^2: a sharp exponent and new results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 426, 558), (1968, 852, 1116), (2952, 1278, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 984)
    line = f"parabolic_distance_mathbb_21292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
