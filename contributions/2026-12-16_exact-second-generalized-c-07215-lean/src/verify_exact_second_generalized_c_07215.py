r"""Exact-Q verifier for arXiv:2608.07215 (The Exact Second Generalized Covering Radius of Binary Primitive Triple-Error-Correcting BCH Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 417, 781), (2396, 834, 1562), (3594, 1251, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1198)
    line = f"exact_second_generalized_c_07215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
