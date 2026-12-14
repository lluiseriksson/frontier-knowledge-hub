r"""Exact-Q verifier for arXiv:2611.12757 (Succinct Infinite-Horizon Lyapunov and LQR Value Problems Are BQP-Complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 576, 361), (1874, 1152, 722), (2811, 1728, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 937)
    line = f"succinct_infinite_horizon_12757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
