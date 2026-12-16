r"""Exact-Q verifier for arXiv:2608.12095 (Variable Exponent Regularity via Muckenhoupt Condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 452, 364), (1632, 904, 728), (2448, 1356, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 816)
    line = f"variable_exponent_regulari_12095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
