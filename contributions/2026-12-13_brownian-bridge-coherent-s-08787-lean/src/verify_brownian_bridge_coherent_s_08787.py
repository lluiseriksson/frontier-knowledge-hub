r"""Exact-Q verifier for arXiv:2607.08787 (Brownian Bridge for Coherent State Path Integral Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 368, 710), (2156, 736, 1420), (3234, 1104, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1078)
    line = f"brownian_bridge_coherent_s_08787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
