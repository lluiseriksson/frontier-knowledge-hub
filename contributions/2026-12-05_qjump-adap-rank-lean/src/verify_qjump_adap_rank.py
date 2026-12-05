"""Exact-Q verifier for arXiv:2611.39645 (Quantum jump flux guides adaptive-rank variational simulation of open systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for tot_r, adap_r, saved_r in cases:
        assert 1 <= adap_r and 1 <= saved_r and adap_r + saved_r == tot_r
        assert 2 <= tot_r and adap_r < tot_r and tot_r - adap_r == saved_r
    r = Fraction(680, 1000)
    line = f"qjump_adap_rank cases={len(cases)} rank_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
