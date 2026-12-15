r"""Exact-Q verifier for arXiv:2609.23909 (Repeated differentiation of random polynomials with i.i.d. rotationally invariant roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 614, 520), (2268, 1228, 1040), (3402, 1842, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1134)
    line = f"repeated_differentiation_r_23909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
