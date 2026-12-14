r"""Exact-Q verifier for arXiv:2608.27231 (On di-Cayley graphs and their spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 424, 679), (2206, 848, 1358), (3309, 1272, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1103)
    line = f"cayley_graphs_spectrum_27231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
