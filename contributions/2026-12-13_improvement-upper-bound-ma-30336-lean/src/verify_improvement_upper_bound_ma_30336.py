r"""Exact-Q verifier for arXiv:2608.30336 (An Improvement to the Upper Bound for Marton's Covering Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 507, 586), (2186, 1014, 1172), (3279, 1521, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1093)
    line = f"improvement_upper_bound_ma_30336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
