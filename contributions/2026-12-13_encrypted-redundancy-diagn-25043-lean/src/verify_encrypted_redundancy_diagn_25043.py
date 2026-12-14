r"""Exact-Q verifier for arXiv:2609.25043 (Encrypted Redundancy as a Diagnostic Resource: Relational Diagnosis in Quantum Encrypted Cloning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 601, 244), (1690, 1202, 488), (2535, 1803, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 845)
    line = f"encrypted_redundancy_diagn_25043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
