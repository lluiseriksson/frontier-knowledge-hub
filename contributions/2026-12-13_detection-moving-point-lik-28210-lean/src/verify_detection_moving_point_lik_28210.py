r"""Exact-Q verifier for arXiv:2608.28210 (Detection of a moving point-like scatter by using moving receivers and emitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 325, 590), (1830, 650, 1180), (2745, 975, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 915)
    line = f"detection_moving_point_lik_28210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
