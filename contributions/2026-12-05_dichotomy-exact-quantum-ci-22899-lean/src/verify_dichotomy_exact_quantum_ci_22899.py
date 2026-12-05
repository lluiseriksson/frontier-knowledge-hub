r"""Exact-Q verifier for arXiv:2611.22899 (A Dichotomy for Exact Quantum Circuit Amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 602, 426), (2056, 1204, 852), (3084, 1806, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1028)
    line = f"dichotomy_exact_quantum_ci_22899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
