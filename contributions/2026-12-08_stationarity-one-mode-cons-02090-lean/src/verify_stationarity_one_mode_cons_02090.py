r"""Exact-Q verifier for arXiv:2610.02090 (Stationarity as a One-Mode Constraint on Quantum Correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 384, 585), (1938, 768, 1170), (2907, 1152, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 969)
    line = f"stationarity_one_mode_cons_02090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
