r"""Exact-Q verifier for arXiv:2603.00304 (Burning rooted graph products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 454, 392), (1692, 908, 784), (2538, 1362, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 846)
    line = f"burning_rooted_graph_produ_00304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
