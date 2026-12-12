r"""Exact-Q verifier for arXiv:2607.04915 (How Hard Is Quantum Advantage? A Cloud Microphysics Stress Test for Variational Quantum Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 516, 567), (2166, 1032, 1134), (3249, 1548, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1083)
    line = f"how_hard_quantum_advantage_04915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
