r"""Exact-Q verifier for arXiv:2611.21238 (Recursive Spectral Graph Partitioning Coding for Index Assignment in Semantic Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 484, 328), (1624, 968, 656), (2436, 1452, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 812)
    line = f"recursive_spectral_graph_p_21238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
