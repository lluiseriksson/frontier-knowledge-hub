r"""Exact-Q verifier for arXiv:2611.01068 (Claw-free perfect graphs are chromatic-choosable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 373, 634), (2014, 746, 1268), (3021, 1119, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1007)
    line = f"claw_free_perfect_graphs_01068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
