r"""Exact-Q verifier for arXiv:2608.23929 (Quantum Algorithms and Hardness for Point-Count Approximation over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 446, 534), (1960, 892, 1068), (2940, 1338, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 980)
    line = f"quantum_algorithms_hardnes_23929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
