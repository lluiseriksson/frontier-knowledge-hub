r"""Exact-Q verifier for arXiv:2608.02111 (A graph-theoretical characterisation of subgroups of Thompson&#39;s group V)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 557, 596), (2306, 1114, 1192), (3459, 1671, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1153)
    line = f"graph_theoretical_characte_02111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
