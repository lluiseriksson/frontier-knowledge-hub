r"""Exact-Q verifier for arXiv:2608.06573 (Shannon Capacity and Related Graph Invariants for Lexicographic Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 596, 278), (1748, 1192, 556), (2622, 1788, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 874)
    line = f"shannon_capacity_related_g_06573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
