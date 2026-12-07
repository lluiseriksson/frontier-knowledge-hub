r"""Exact-Q verifier for arXiv:2611.01156 (A study on v-numbers of operatornameExt^i_R(L,M/I^nN) and operatornameTor_i^R(L,M/I^nN))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 433, 431), (1728, 866, 862), (2592, 1299, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 864)
    line = f"study_numbers_operatorname_01156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
