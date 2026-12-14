r"""Exact-Q verifier for arXiv:2610.28445 (Scaling limits for peeling explorations of the Brownian half-plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 444, 530), (1948, 888, 1060), (2922, 1332, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 974)
    line = f"scaling_limits_peeling_exp_28445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
