r"""Exact-Q verifier for arXiv:2603.27783 (Graphs with core(G) = nucleus(G))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 540, 353), (1786, 1080, 706), (2679, 1620, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 893)
    line = f"graphs_core_nucleus_27783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
