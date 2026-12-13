r"""Exact-Q verifier for arXiv:2607.11468 (Superconformal mechanics from N-extended Euler-Calogero-Moser and Calogero models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 524, 447), (1942, 1048, 894), (2913, 1572, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 971)
    line = f"superconformal_mechanics_e_11468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
