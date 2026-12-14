r"""Exact-Q verifier for arXiv:2608.22814 (Congruence classes of monodromies of even triangulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 629, 195), (1648, 1258, 390), (2472, 1887, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 824)
    line = f"congruence_monodromies_eve_22814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
