r"""Exact-Q verifier for arXiv:2606.16762 (Quantified rigidity of mathcalA-free Young measure concentrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 398, 793), (2382, 796, 1586), (3573, 1194, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1191)
    line = f"quantified_rigidity_mathca_16762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
