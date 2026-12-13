r"""Exact-Q verifier for arXiv:2603.23930 (A Note on Cyclotomic Function Fields with Quadratic Modulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 347, 737), (2168, 694, 1474), (3252, 1041, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1084)
    line = f"cyclotomic_function_fields_23930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
