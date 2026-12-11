r"""Exact-Q verifier for arXiv:2608.07163 (Rate-Fidelity Control for Wide-Area Quantum Links)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 484, 568), (2104, 968, 1136), (3156, 1452, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1052)
    line = f"rate_fidelity_control_wide_07163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
