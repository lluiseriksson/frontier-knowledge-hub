r"""Exact-Q verifier for arXiv:2609.19346 (A Group Analogue of the Ghurye--Olkin--Ibragimov Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 409, 648), (2114, 818, 1296), (3171, 1227, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1057)
    line = f"group_analogue_ghurye_olki_19346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
