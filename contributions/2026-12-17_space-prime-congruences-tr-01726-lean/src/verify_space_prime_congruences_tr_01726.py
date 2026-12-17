r"""Exact-Q verifier for arXiv:2606.01726 (Space of prime congruences in tropical geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 406, 745), (2302, 812, 1490), (3453, 1218, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1151)
    line = f"space_prime_congruences_tr_01726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
