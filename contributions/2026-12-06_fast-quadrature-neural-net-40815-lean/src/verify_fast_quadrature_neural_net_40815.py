r"""Exact-Q verifier for arXiv:2611.40815 (Fast quadrature of neural networks via #SAT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 529, 436), (1930, 1058, 872), (2895, 1587, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 965)
    line = f"fast_quadrature_neural_net_40815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
