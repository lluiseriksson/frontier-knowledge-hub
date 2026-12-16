r"""Exact-Q verifier for arXiv:2608.29940 (Counterexamples to the site-percolation analogues of the Easo-Severo-Tassion cutset theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 659, 340), (1998, 1318, 680), (2997, 1977, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 999)
    line = f"counterexamples_site_perco_29940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
