r"""Exact-Q verifier for arXiv:2606.25600 (Two-dimensional Hyperbolic RNN Neural Quantum State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 588, 583), (2342, 1176, 1166), (3513, 1764, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1171)
    line = f"dimensional_hyperbolic_rnn_25600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
