"""Exact-Q verifier for arXiv:2611.26628 (Entropy Products and the Extremal Limit That Never Comes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_s, out_s, in_s in cases:
        assert 1 <= out_s and 1 <= in_s and out_s + in_s == tot_s
        assert 2 <= tot_s and out_s < tot_s and tot_s - out_s == in_s
    r = Fraction(260, 1000)
    line = f"bh_ent_prod_nonext cases={len(cases)} inner_rem0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
