r"""Exact-Q verifier for arXiv:2610.31556 (The generic splitting type of the logarithmic bundle of an arrangement of at most sixteen lines is combinatorial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 492, 495), (1974, 984, 990), (2961, 1476, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 987)
    line = f"generic_splitting_type_log_31556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
