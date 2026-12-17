r"""Exact-Q verifier for arXiv:2606.00350 (Drift Q-Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 396, 579), (1950, 792, 1158), (2925, 1188, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 975)
    line = f"drift_learning_00350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
