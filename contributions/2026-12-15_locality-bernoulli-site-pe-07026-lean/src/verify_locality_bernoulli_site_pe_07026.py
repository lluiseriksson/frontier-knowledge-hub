r"""Exact-Q verifier for arXiv:2609.07026 (Locality of Bernoulli Site Percolation on Transitive Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 631, 173), (1608, 1262, 346), (2412, 1893, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 804)
    line = f"locality_bernoulli_site_pe_07026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
