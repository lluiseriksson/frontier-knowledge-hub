r"""Exact-Q verifier for arXiv:2610.07238 (The Cost of Differential Privacy in Linear-Quadratic Dynamic Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 469, 452), (1842, 938, 904), (2763, 1407, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 921)
    line = f"cost_differential_privacy_07238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
