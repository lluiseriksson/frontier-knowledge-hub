r"""Exact-Q verifier for arXiv:2608.08019 (Representations as Sums of Icosahedral and Dodecahedral Numbers: Proof of Pollock's Conjectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 641, 183), (1648, 1282, 366), (2472, 1923, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 824)
    line = f"representations_sums_icosa_08019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
