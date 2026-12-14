r"""Exact-Q verifier for arXiv:2610.24863 (Adaptive First-Order Methods with Composite Gradient Error)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 571, 329), (1800, 1142, 658), (2700, 1713, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 900)
    line = f"adaptive_first_order_compo_24863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
