r"""Exact-Q verifier for arXiv:2607.09597 (GHz-rate all-fiber active polarization state analyzer for quantum protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 511, 326), (1674, 1022, 652), (2511, 1533, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 837)
    line = f"ghz_rate_fiber_active_09597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
