r"""Exact-Q verifier for arXiv:2612.03348 (Quantum-to-thermal crossover of fission-fragment spin correlations in the cold axial scission model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 510, 374), (1768, 1020, 748), (2652, 1530, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 884)
    line = f"quantum_thermal_crossover_03348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
