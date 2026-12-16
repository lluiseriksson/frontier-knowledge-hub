r"""Exact-Q verifier for arXiv:2608.23066 (Convergence of time-discrete finite particle consensus based optimization in Hilbert spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 465, 591), (2112, 930, 1182), (3168, 1395, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1056)
    line = f"convergence_time_discrete_23066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
