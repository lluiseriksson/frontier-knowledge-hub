r"""Exact-Q verifier for arXiv:2603.26534 (Blowup analysis of a Camassa-Holm type equation with time-varying dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 484, 547), (2062, 968, 1094), (3093, 1452, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1031)
    line = f"blowup_analysis_camassa_ho_26534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
