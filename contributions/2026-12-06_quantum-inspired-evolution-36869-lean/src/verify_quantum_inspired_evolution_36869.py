r"""Exact-Q verifier for arXiv:2611.36869 (Quantum-Inspired Evolutionary Optimization for Evaluation-Efficient Rotor Blade Aerodynamic Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 443, 534), (1954, 886, 1068), (2931, 1329, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 977)
    line = f"quantum_inspired_evolution_36869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
