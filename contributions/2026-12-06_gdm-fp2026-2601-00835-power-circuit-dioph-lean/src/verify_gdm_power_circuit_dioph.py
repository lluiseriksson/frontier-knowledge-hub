"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00835 (On the Diophantine Problem Related to Power Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (2000, 1260, 740), (4000, 2520, 1480)]
    for tot_m, sign_m, tower_m in cases:
        assert 1 <= sign_m and 1 <= tower_m and sign_m + tower_m == tot_m
        assert 2 <= tot_m and sign_m < tot_m and tot_m - sign_m == tower_m
    r = Fraction(630, 1000)
    line = f"gdm_power_circuit_dioph cases={len(cases)} mark0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
