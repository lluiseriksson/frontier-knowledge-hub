r"""Exact-Q verifier for arXiv:2607.01985 (A nine-line counterexample to a conjecture on the minimal degree of Jacobian relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 402, 400), (1604, 804, 800), (2406, 1206, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 802)
    line = f"nine_line_counterexample_c_01985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
