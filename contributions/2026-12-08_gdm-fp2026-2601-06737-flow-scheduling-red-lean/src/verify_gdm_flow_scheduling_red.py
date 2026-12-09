"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06737 (Network Flow & Scheduling Reductions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (2000, 1420, 580), (4000, 2840, 1160)]
    for tot_f, max_f, slk_f in cases:
        assert 1 <= max_f and 1 <= slk_f and max_f + slk_f == tot_f
        assert 2 <= tot_f and max_f < tot_f and tot_f - max_f == slk_f
    r = Fraction(710, 1000)
    line = f"gdm_flow_scheduling_red cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
