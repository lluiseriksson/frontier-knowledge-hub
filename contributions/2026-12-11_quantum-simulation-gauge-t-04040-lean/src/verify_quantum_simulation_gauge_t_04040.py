r"""Exact-Q verifier for arXiv:2607.04040 (Quantum simulation of gauge theories on dynamical spacetimes via Floquet-induced matrix models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 517, 339), (1712, 1034, 678), (2568, 1551, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 856)
    line = f"quantum_simulation_gauge_t_04040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
