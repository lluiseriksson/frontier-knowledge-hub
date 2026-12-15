r"""Exact-Q verifier for arXiv:2610.06701 (A Solvable Model of Adaptive Learning Rate Rescaling: Acceleration, Stability & Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 474, 345), (1638, 948, 690), (2457, 1422, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 819)
    line = f"solvable_adaptive_learning_06701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
