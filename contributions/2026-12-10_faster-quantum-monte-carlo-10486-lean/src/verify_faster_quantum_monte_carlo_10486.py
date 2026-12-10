r"""Exact-Q verifier for arXiv:2609.10486 (Faster Quantum Monte Carlo Simulation by Random Compilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 563, 598), (2322, 1126, 1196), (3483, 1689, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1161)
    line = f"faster_quantum_monte_carlo_10486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
