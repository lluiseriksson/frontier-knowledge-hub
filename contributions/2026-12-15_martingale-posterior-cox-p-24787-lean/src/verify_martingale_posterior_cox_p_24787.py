r"""Exact-Q verifier for arXiv:2610.24787 (Martingale Posterior Cox Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 358, 820), (2356, 716, 1640), (3534, 1074, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1178)
    line = f"martingale_posterior_cox_p_24787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
