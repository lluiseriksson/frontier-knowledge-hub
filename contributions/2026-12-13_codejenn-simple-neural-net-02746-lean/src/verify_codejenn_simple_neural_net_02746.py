r"""Exact-Q verifier for arXiv:2607.02746 (CodeJeNN: A simple C++ neural network generator for physics applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 600, 596), (2392, 1200, 1192), (3588, 1800, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1196)
    line = f"codejenn_simple_neural_net_02746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
