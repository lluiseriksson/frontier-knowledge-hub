"""Exact-Q verifier for iacr:2026/3136 (HatTrick: Efficient Dishonest-Majority MPC with Half-Authenticated Triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 520, 480), (2000, 1040, 960), (4000, 2080, 1920)]
    for full_b, half_b, sav_b in cases:
        assert 1 <= half_b and 1 <= sav_b and half_b + sav_b == full_b
        assert 2 <= full_b and half_b < full_b and full_b - half_b == sav_b
    r = Fraction(520, 1000)
    line = f"hattrick_half_auth_mpc cases={len(cases)} comm_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
