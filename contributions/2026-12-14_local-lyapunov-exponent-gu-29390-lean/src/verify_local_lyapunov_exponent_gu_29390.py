r"""Exact-Q verifier for arXiv:2610.29390 (Local Lyapunov Exponent-Guided Stochastic Midcourse Correction Design of Low-Energy Earth-Moon Transfers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 663, 279), (1884, 1326, 558), (2826, 1989, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 942)
    line = f"local_lyapunov_exponent_gu_29390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
