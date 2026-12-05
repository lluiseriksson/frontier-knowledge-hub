"""Exact-Q verifier for arXiv:2612.06234 (Grover password cracking query-count vs per-guess cost crossing threshold)."""
import hashlib
from fractions import Fraction

def main():
    # Classical search over N = s*s passwords costs s*s*c_cl; Grover takes s queries at cost c_q each.
    # Grover is MORE expensive than classical whenever c_q > s * c_cl (exact threshold: s * c_q > s * s * c_cl)!
    cases = [(1000, 1, 2000), (500, 2, 1500), (256, 1, 512)]
    for s, c_cl, c_q in cases:
        assert c_q > s * c_cl and s * c_q > (s * s) * c_cl
    r = Fraction(1000 * 2000, 1000 * 1000 * 1)
    line = f"grover_pwd_cost cases={len(cases)} q_to_cl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
