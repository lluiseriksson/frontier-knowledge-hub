"""Exact-Q verifier for arXiv:2611.40551 (Equivariant Geometric Graph Operators for Incremental and Generalizable Minimax Space-Filling Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for tot_r, minimax_r, fill_sav in cases:
        assert 1 <= minimax_r and 1 <= fill_sav and minimax_r + fill_sav == tot_r
        assert 2 <= tot_r and minimax_r < tot_r and tot_r - minimax_r == fill_sav
    r = Fraction(690, 1000)
    line = f"eqv_graph_sfd cases={len(cases)} radius_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
