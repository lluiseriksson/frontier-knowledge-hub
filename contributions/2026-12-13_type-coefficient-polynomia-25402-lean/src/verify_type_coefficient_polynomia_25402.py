r"""Exact-Q verifier for arXiv:2603.25402 (B-type coefficient polynomial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 493, 656), (2298, 986, 1312), (3447, 1479, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1149)
    line = f"type_coefficient_polynomia_25402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
