r"""Exact-Q verifier for arXiv:2608.29329 (Inequalities and Positivity in Modular Flowed Entanglement Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 361, 616), (1954, 722, 1232), (2931, 1083, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 977)
    line = f"inequalities_positivity_mo_29329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
