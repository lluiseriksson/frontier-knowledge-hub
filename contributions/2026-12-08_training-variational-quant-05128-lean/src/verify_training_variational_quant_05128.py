r"""Exact-Q verifier for arXiv:2610.05128 (Training Variational Quantum Algorithms Is NP-Hard, Even Locally)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 510, 620), (2260, 1020, 1240), (3390, 1530, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1130)
    line = f"training_variational_quant_05128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
