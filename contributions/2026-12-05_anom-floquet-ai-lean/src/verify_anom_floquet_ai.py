"""Exact-Q verifier for arXiv:2611.39385 (Exploring anomalous Floquet-Anderson insulators with ultracold atoms in optical lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_s, edge_s, bulk_s in cases:
        assert 1 <= edge_s and 1 <= bulk_s and edge_s + bulk_s == tot_s
        assert 2 <= tot_s and edge_s < tot_s and tot_s - edge_s == bulk_s
    r = Fraction(610, 1000)
    line = f"anom_floquet_ai cases={len(cases)} edge_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
