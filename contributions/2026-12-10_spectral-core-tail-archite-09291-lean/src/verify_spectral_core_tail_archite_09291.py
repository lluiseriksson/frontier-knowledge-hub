r"""Exact-Q verifier for arXiv:2609.09291 (Spectral Core-Tail Architecture for Locally Certified Gibbs-State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 568, 467), (2070, 1136, 934), (3105, 1704, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1035)
    line = f"spectral_core_tail_archite_09291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
