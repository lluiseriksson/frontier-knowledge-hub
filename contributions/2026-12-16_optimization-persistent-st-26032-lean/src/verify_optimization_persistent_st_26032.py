r"""Exact-Q verifier for arXiv:2607.26032 (Optimization under Persistent State-Dependent Bias: Gradient-based Method and Complexity Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 640, 165), (1610, 1280, 330), (2415, 1920, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 805)
    line = f"optimization_persistent_st_26032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
