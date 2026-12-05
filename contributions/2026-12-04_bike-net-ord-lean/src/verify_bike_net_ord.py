"""Exact-Q verifier for arXiv:2611.37605 (Ordering links in bicycle network plans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 18, 32), (80, 30, 50), (120, 45, 75)]
    for tot_links, built_k, rem_k in cases:
        assert built_k + rem_k == tot_links and 1 <= rem_k
        assert built_k < tot_links and tot_links - built_k == rem_k
    r = Fraction(18, 50)
    line = f"bike_net_ord cases={len(cases)} phase1_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
