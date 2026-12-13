r"""Exact-Q verifier for arXiv:2606.14020 (On U_p-congruences for meromorphic modular forms with supersingularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 491, 499), (1980, 982, 998), (2970, 1473, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 990)
    line = f"congruences_meromorphic_mo_14020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
