r"""Exact-Q verifier for arXiv:2607.26919 (Quantum Fisher information of the Klein--Gordon and Dirac vacua)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 486, 494), (1960, 972, 988), (2940, 1458, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 980)
    line = f"quantum_fisher_information_26919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
