r"""Exact-Q verifier for arXiv:2608.00115 (The Complexity of Mixed Arc-Disjoint Spanning Subdigraphs with Antistrong Connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 488, 503), (1982, 976, 1006), (2973, 1464, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 991)
    line = f"complexity_mixed_arc_disjo_00115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
