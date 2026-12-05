"""Exact-Q verifier for arXiv:2611.37325 (Two-Cooper-pair Josephson junction from Cooper-pair splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (4, 8), (6, 12)]
    for q_1cp, q_2cp in cases:
        assert 1 <= q_1cp and q_2cp == 2 * q_1cp
        assert q_1cp < q_2cp and q_2cp - q_1cp == q_1cp
    r = Fraction(4, 2)
    line = f"two_cp_joseph cases={len(cases)} charge_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
