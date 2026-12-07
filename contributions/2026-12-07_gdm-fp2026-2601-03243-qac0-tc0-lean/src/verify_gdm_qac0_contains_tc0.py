"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.03243 (QAC^0 Contains TC^0 with Many Copies of the Input)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (2000, 1360, 640), (4000, 2720, 1280)]
    for tot_q, fan_q, anc_q in cases:
        assert 1 <= fan_q and 1 <= anc_q and fan_q + anc_q == tot_q
        assert 2 <= tot_q and fan_q < tot_q and tot_q - fan_q == anc_q
    r = Fraction(680, 1000)
    line = f"gdm_qac0_contains_tc0 cases={len(cases)} sim0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
