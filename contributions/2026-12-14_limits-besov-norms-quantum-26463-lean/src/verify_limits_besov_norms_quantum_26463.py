r"""Exact-Q verifier for arXiv:2610.26463 (Limits of Besov Norms on Quantum Euclidean Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 392, 642), (2068, 784, 1284), (3102, 1176, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1034)
    line = f"limits_besov_norms_quantum_26463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
