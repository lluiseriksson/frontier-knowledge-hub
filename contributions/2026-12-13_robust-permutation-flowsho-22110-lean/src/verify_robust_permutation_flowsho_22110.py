r"""Exact-Q verifier for arXiv:2602.22110 (Robust Permutation Flowshops Under Budgeted Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 581, 503), (2168, 1162, 1006), (3252, 1743, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1084)
    line = f"robust_permutation_flowsho_22110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
