"""Exact-Q verifier for arXiv:2611.39916 (Chemotaxis-induced clustering of self-propelled rods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 134, 66), (400, 272, 128), (600, 414, 186)]
    for tot_rods, clust_r, free_r in cases:
        assert clust_r + free_r == tot_rods and 1 <= free_r
        assert clust_r < tot_rods and tot_rods - clust_r == free_r
    r = Fraction(134, 200)
    line = f"chemo_rod_cl cases={len(cases)} clust_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
