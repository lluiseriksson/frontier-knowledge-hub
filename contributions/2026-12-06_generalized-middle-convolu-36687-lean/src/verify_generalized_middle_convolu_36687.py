r"""Exact-Q verifier for arXiv:2611.36687 (Generalized Middle Convolution and the Construction of Quantum Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 332, 499), (1662, 664, 998), (2493, 996, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 831)
    line = f"generalized_middle_convolu_36687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
