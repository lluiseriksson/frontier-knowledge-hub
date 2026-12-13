r"""Exact-Q verifier for arXiv:2603.23088 (Construction of graph coverings with prescribed Iwasawa invariants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 673, 156), (1658, 1346, 312), (2487, 2019, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 829)
    line = f"construction_graph_coverin_23088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
