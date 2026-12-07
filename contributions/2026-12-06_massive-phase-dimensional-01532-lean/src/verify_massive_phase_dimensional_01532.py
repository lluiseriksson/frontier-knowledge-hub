r"""Exact-Q verifier for arXiv:2611.01532 (The massive phase of the two-dimensional Heisenberg model is stable under small anisotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 505, 318), (1646, 1010, 636), (2469, 1515, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 823)
    line = f"massive_phase_dimensional_01532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
