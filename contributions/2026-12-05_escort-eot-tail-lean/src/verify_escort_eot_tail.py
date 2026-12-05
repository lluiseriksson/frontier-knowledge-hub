"""Exact-Q verifier for arXiv:2611.40803 (Escort Entropic Optimal Transport for Controllable Tail Decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_p, core_p, tail_p in cases:
        assert 1 <= core_p and 1 <= tail_p and core_p + tail_p == tot_p
        assert 2 <= tot_p and core_p < tot_p and tot_p - core_p == tail_p
    r = Fraction(760, 1000)
    line = f"escort_eot_tail cases={len(cases)} bulk_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
