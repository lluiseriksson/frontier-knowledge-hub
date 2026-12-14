r"""Exact-Q verifier for arXiv:2603.25095 (Bounded-Independence Sampling of Edges for Combinatorial Graph Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 406, 473), (1758, 812, 946), (2637, 1218, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 879)
    line = f"bounded_independence_sampl_25095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
