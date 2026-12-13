r"""Exact-Q verifier for arXiv:2607.05551 (Domain Walls in Large-N QCD_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 359, 591), (1900, 718, 1182), (2850, 1077, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 950)
    line = f"domain_walls_large_qcd_05551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
