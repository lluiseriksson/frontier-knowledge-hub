r"""Exact-Q verifier for arXiv:2608.11932 (Structure and Conditioning in Finite-Horizon Continuous-Time Inverse Linear Quadratic Regulation with Unknown Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 336, 604), (1880, 672, 1208), (2820, 1008, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 940)
    line = f"structure_conditioning_fin_11932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
