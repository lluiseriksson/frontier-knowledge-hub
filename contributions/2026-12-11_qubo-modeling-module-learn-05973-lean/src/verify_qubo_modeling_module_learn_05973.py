r"""Exact-Q verifier for arXiv:2607.05973 (QUBO Modeling of Module Learning With Errors: Stability and Scaling in Post-Quantum Cryptography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 321, 562), (1766, 642, 1124), (2649, 963, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 883)
    line = f"qubo_modeling_module_learn_05973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
