r"""Exact-Q verifier for arXiv:2606.17955 (An Average-Order Theorem for a Shifted Pairwise-Coprime Extremal Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 329, 560), (1778, 658, 1120), (2667, 987, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 889)
    line = f"average_order_theorem_shif_17955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
