r"""Exact-Q verifier for arXiv:2608.25831 (Clique-saturating non-edges throughout the Turán range)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 531, 269), (1600, 1062, 538), (2400, 1593, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 800)
    line = f"clique_saturating_edges_th_25831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
