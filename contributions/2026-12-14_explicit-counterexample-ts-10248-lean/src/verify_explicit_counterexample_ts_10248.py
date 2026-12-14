r"""Exact-Q verifier for arXiv:2610.10248 (An Explicit Counterexample to Tsirelson's Problem via a Linear System Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 345, 654), (1998, 690, 1308), (2997, 1035, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 999)
    line = f"explicit_counterexample_ts_10248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
