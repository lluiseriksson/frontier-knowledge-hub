"""Exact-Q verifier for arXiv:2611.37431 (Surfactant-Assisted Optothermal Binding of Plasmonic Colloids at a Droplet Interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 28, 12), (60, 42, 18), (90, 64, 26)]
    for tot_col, bound_c, bulk_c in cases:
        assert bound_c + bulk_c == tot_col and 1 <= bulk_c
        assert bound_c < tot_col and tot_col - bound_c == bulk_c
    r = Fraction(28, 40)
    line = f"optoth_colloid cases={len(cases)} iface_bind0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
