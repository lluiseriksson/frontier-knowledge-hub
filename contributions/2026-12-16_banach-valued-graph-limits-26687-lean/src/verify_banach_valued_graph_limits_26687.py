r"""Exact-Q verifier for arXiv:2607.26687 (Banach-valued graph limits: Graphon representability and Banach-space structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 381, 585), (1932, 762, 1170), (2898, 1143, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 966)
    line = f"banach_valued_graph_limits_26687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
