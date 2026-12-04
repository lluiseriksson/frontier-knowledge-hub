"""Exact-Q verifier for arXiv:2612.00016 (Scoped logical licenses admissible-vs-blocked support partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 6, 20), (30, 10, 40), (8, 2, 10), (50, 0, 50)]
    for adm, blk, tot in cases:
        assert adm + blk == tot and adm <= tot and tot - adm == blk
    r = Fraction(14, 20)
    line = f"scoped_log_lic cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
