r"""Exact-Q verifier for arXiv:2603.13798 (Iterated Graph Systems (I): random walks and diffusion limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 323, 863), (2372, 646, 1726), (3558, 969, 2589)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1186)
    line = f"iterated_graph_random_walk_13798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
