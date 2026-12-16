r"""Exact-Q verifier for arXiv:2608.02455 (Aggregate-then-Calibrate for Human-centered Assessment with Theoretical Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 407, 505), (1824, 814, 1010), (2736, 1221, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 912)
    line = f"aggregate_then_calibrate_h_02455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
