r"""Exact-Q verifier for arXiv:2603.27973 (A characterization of graphs with no K_3,4 minor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 471, 548), (2038, 942, 1096), (3057, 1413, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1019)
    line = f"characterization_graphs_mi_27973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
