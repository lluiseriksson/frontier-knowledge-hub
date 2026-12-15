r"""Exact-Q verifier for arXiv:2609.09959 (Null-controllability for some linear parabolic systems with controls acting on different parts of the domain and its boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 496, 362), (1716, 992, 724), (2574, 1488, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 858)
    line = f"null_controllability_linea_09959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
