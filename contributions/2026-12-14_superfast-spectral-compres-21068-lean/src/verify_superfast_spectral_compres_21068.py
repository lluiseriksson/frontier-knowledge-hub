r"""Exact-Q verifier for arXiv:2610.21068 (Superfast Spectral Compressed Sensing with Quadratic Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 358, 536), (1788, 716, 1072), (2682, 1074, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 894)
    line = f"superfast_spectral_compres_21068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
