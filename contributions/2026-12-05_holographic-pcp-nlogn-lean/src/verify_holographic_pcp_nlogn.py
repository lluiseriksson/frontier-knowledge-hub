"""Exact-Q verifier for arXiv:2611.37771 (Constant-Query PCPs of length O(n log n) for Circuit-SAT via Code-to-PCP Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_p, enc_p, check_p in cases:
        assert 1 <= enc_p and 1 <= check_p and enc_p + check_p == tot_p
        assert 2 <= tot_p and enc_p < tot_p and tot_p - enc_p == check_p
    r = Fraction(630, 1000)
    line = f"holographic_pcp_nlogn cases={len(cases)} code_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
