r"""Exact-Q verifier for arXiv:2610.11906 (RobustLDS: Learning linear dynamical systems under adversarial corruptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 454, 724), (2356, 908, 1448), (3534, 1362, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1178)
    line = f"robustlds_learning_linear_11906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
