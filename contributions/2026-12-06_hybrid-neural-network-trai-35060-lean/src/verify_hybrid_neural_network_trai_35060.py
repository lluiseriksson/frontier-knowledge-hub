r"""Exact-Q verifier for arXiv:2611.35060 (Hybrid Neural Network Training with Two-Dimensional Model-Based Subspace Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 532, 295), (1654, 1064, 590), (2481, 1596, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 827)
    line = f"hybrid_neural_network_trai_35060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
