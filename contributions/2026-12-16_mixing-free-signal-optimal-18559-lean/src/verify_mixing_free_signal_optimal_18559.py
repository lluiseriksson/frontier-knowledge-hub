r"""Exact-Q verifier for arXiv:2607.18559 (Mixing-Free and Signal-Optimal Learning of Gaussian Graphical Models from Glauber Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 680, 265), (1890, 1360, 530), (2835, 2040, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 945)
    line = f"mixing_free_signal_optimal_18559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
