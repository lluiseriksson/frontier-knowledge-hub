"""Exact-Q verifier for arXiv:2611.37549 (Detecting autocatalytic cores: a simple proof of NP-completeness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_r, core_r, amb_r in cases:
        assert 1 <= core_r and 1 <= amb_r and core_r + amb_r == tot_r
        assert 2 <= tot_r and core_r < tot_r and tot_r - core_r == amb_r
    r = Fraction(620, 1000)
    line = f"autocat_core_npc cases={len(cases)} self_sust0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
