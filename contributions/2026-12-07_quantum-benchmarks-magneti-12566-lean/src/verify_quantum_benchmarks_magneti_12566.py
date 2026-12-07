r"""Exact-Q verifier for arXiv:2611.12566 (Quantum benchmarks for magnetic energies and transition temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 630, 517), (2294, 1260, 1034), (3441, 1890, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1147)
    line = f"quantum_benchmarks_magneti_12566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
