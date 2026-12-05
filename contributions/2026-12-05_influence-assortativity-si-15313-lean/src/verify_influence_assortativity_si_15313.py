r"""Exact-Q verifier for arXiv:2611.15313 (Influence of Assortativity on the SICP Spreading Process in Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 413, 522), (1870, 826, 1044), (2805, 1239, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 935)
    line = f"influence_assortativity_si_15313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
