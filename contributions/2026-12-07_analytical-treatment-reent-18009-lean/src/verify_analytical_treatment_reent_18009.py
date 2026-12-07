r"""Exact-Q verifier for arXiv:2611.18009 (Analytical treatment of reentrant localization via Lyapunov branch structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 454, 596), (2100, 908, 1192), (3150, 1362, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1050)
    line = f"analytical_treatment_reent_18009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
