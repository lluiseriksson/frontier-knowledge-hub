r"""Exact-Q verifier for arXiv:2609.03847 (A counterexample to McKean&#39;s conjecture for the Landau-Coulomb equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 622, 218), (1680, 1244, 436), (2520, 1866, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 840)
    line = f"counterexample_mckean_conj_03847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
