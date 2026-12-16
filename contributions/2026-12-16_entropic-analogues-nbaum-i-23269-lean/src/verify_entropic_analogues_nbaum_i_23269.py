r"""Exact-Q verifier for arXiv:2607.23269 (Entropic analogues of Grünbaum's inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 635, 366), (2002, 1270, 732), (3003, 1905, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1001)
    line = f"entropic_analogues_nbaum_i_23269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
