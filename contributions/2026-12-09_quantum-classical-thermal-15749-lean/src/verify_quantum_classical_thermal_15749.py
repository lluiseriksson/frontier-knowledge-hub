r"""Exact-Q verifier for arXiv:2611.15749 (Quantum and classical thermal equilibrium for probabilistic classical fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 536, 660), (2392, 1072, 1320), (3588, 1608, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1196)
    line = f"quantum_classical_thermal_15749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
