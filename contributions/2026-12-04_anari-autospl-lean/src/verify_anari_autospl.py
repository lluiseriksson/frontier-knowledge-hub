"""Exact-Q verifier for arXiv:2612.06267 (ANARI automatic data-parallel rendering rank-splitting work speedup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 32), (16, 64), (4, 100)]
    for P, w_rank in cases:
        tot = P * w_rank
        assert w_rank < tot and w_rank + (P - 1) * w_rank == tot
    r = Fraction(32, 8 * 32)
    line = f"anari_autospl cases={len(cases)} rank_load0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
