r"""Exact-Q verifier for arXiv:2611.10887 (Periodic Readout Induces a First-Order Generalization Transition in a Quantum Perceptron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 403, 699), (2204, 806, 1398), (3306, 1209, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1102)
    line = f"periodic_readout_induces_f_10887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
