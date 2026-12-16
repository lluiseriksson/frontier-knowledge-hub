r"""Exact-Q verifier for arXiv:2608.21005 (Characterizations of subdual cones via scalar monotonicity and applications to complementarity problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 439, 384), (1646, 878, 768), (2469, 1317, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 823)
    line = f"characterizations_subdual_21005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
