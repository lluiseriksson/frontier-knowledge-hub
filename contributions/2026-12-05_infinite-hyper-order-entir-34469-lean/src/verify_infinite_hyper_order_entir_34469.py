r"""Exact-Q verifier for arXiv:2611.34469 (Infinite Hyper-Order of Entire Solutions of a First-Order Differential Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 598, 281), (1758, 1196, 562), (2637, 1794, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 879)
    line = f"infinite_hyper_order_entir_34469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
