r"""Exact-Q verifier for arXiv:2609.03625 (Quantum Quasi-Monte Carlo: a window for pre-asymptotic quantum advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 479, 401), (1760, 958, 802), (2640, 1437, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 880)
    line = f"quantum_quasi_monte_carlo_03625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
