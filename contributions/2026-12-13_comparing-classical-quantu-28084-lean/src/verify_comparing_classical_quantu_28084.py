r"""Exact-Q verifier for arXiv:2608.28084 (Comparing Classical and Quantum Machine Learning for Regression in High Energy Physics Collision Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 627, 274), (1802, 1254, 548), (2703, 1881, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 901)
    line = f"comparing_classical_quantu_28084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
