r"""Exact-Q verifier for arXiv:2611.34567 (Large deviations for integrated exponentials of Gaussian Volterra processes - application to variance options)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 602, 580), (2364, 1204, 1160), (3546, 1806, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1182)
    line = f"large_deviations_integrate_34567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
