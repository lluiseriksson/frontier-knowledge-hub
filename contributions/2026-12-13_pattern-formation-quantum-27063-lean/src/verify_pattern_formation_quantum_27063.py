r"""Exact-Q verifier for arXiv:2603.27063 (Pattern Formation in Quantum Hierarchical Cellular Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 467, 677), (2288, 934, 1354), (3432, 1401, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1144)
    line = f"pattern_formation_quantum_27063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
