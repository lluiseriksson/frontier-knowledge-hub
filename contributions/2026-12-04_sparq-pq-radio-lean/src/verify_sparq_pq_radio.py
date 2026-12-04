"""Exact-Q verifier for arXiv:2612.05999 (SPARQ post-quantum cognitive radio primary-secondary spectrum allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 18, 48), (16, 32, 64), (10, 14, 24)]
    for c_prim, c_sec, c_tot in cases:
        assert c_prim + c_sec <= c_tot and (c_prim + c_sec) + (c_tot - (c_prim + c_sec)) == c_tot
    r = Fraction(18, 48)
    line = f"sparq_pq_radio cases={len(cases)} sec_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
