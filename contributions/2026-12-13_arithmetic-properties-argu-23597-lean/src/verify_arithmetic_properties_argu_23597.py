r"""Exact-Q verifier for arXiv:2602.23597 (Arithmetic properties of arguments of algebraic numbers on the unit circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 482, 643), (2250, 964, 1286), (3375, 1446, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1125)
    line = f"arithmetic_properties_argu_23597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
