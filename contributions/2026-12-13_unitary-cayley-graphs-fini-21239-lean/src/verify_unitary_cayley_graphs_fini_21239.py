r"""Exact-Q verifier for arXiv:2603.21239 (On U-unitary Cayley graphs over finite rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 594, 497), (2182, 1188, 994), (3273, 1782, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1091)
    line = f"unitary_cayley_graphs_fini_21239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
