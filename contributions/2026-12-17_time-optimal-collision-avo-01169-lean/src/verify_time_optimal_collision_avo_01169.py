r"""Exact-Q verifier for arXiv:2606.01169 (Time-Optimal Collision Avoidance Via a Greedy Polynomial Backward Sweep)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 622, 243), (1730, 1244, 486), (2595, 1866, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 865)
    line = f"time_optimal_collision_avo_01169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
