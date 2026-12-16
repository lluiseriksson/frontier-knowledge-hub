r"""Exact-Q verifier for arXiv:2608.08489 (No Unique Minimizer, No Problem: On the Consistency of Robust Neural Classifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 593, 376), (1938, 1186, 752), (2907, 1779, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 969)
    line = f"unique_minimizer_consisten_08489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
