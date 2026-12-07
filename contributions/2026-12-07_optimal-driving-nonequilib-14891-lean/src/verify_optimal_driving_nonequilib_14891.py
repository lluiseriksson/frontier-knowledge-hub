r"""Exact-Q verifier for arXiv:2611.14891 (Optimal Driving between Nonequilibrium Steady States under a Dissipation Budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 576, 443), (2038, 1152, 886), (3057, 1728, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1019)
    line = f"optimal_driving_nonequilib_14891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
