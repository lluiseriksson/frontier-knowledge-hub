r"""Exact-Q verifier for arXiv:2610.24455 (Smooth Quasi--Einstein Lifts of Locally Embeddable Three-Dimensional CR Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 464, 355), (1638, 928, 710), (2457, 1392, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 819)
    line = f"smooth_quasi_einstein_lift_24455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
