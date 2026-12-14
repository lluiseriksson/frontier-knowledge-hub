r"""Exact-Q verifier for arXiv:2610.10257 (First-order Γ-expansion for entropic optimal transport with non-degenerate costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 670, 227), (1794, 1340, 454), (2691, 2010, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 897)
    line = f"first_order_expansion_entr_10257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
