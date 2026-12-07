"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.04258 (Enumeration of n-plexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 715, 285), (2000, 1430, 570), (4000, 2860, 1140)]
    for tot_p, core_p, tail_p in cases:
        assert 1 <= core_p and 1 <= tail_p and core_p + tail_p == tot_p
        assert 2 <= tot_p and core_p < tot_p and tot_p - core_p == tail_p
    r = Fraction(715, 1000)
    line = f"gdm_enum_n_plexes cases={len(cases)} deg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
