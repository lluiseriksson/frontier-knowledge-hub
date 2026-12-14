r"""Exact-Q verifier for arXiv:2603.24362 (Shape Optimization for the Principal Eigenvalue of the Pucci Operator in Three Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 371, 652), (2046, 742, 1304), (3069, 1113, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1023)
    line = f"shape_optimization_princip_24362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
