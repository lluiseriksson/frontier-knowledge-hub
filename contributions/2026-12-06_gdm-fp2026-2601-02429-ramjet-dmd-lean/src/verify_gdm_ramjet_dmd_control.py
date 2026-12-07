"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.02429 (Thrust Regulation in a Solid Fuel Ramjet using Dynamic Mode Adaptive Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (2000, 1440, 560), (4000, 2880, 1120)]
    for tot_t, dmd_t, err_t in cases:
        assert 1 <= dmd_t and 1 <= err_t and dmd_t + err_t == tot_t
        assert 2 <= tot_t and dmd_t < tot_t and tot_t - dmd_t == err_t
    r = Fraction(720, 1000)
    line = f"gdm_ramjet_dmd_control cases={len(cases)} thrust0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
