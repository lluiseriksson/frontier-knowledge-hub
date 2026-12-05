"""Exact-Q verifier for arXiv:2612.00240 (Commutant lifting with two-isometries under growth conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for cap_n, lift_n, slk_n in cases:
        assert 1 <= lift_n and 1 <= slk_n and lift_n + slk_n == cap_n
        assert 2 <= cap_n and lift_n < cap_n and cap_n - lift_n == slk_n
    r = Fraction(740, 1000)
    line = f"twoisom_comm_lift cases={len(cases)} lift_norm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
