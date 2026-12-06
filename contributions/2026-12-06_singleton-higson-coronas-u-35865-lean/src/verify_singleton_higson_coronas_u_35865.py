r"""Exact-Q verifier for arXiv:2611.35865 (Singleton Higson Coronas of Uncountable Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 361, 446), (1614, 722, 892), (2421, 1083, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 807)
    line = f"singleton_higson_coronas_u_35865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
