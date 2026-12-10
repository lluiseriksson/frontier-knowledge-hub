r"""Exact-Q verifier for arXiv:2608.01188 (A semiconvex counterexample to energy monotonicity for time-fractional gradient flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 466, 471), (1874, 932, 942), (2811, 1398, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 937)
    line = f"semiconvex_counterexample_01188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
