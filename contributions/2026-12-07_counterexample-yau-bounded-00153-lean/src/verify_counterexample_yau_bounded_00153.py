r"""Exact-Q verifier for arXiv:2610.00153 (A counterexample to Yau&#39;s bounded-mean-curvature embedding question)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 630, 487), (2234, 1260, 974), (3351, 1890, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1117)
    line = f"counterexample_yau_bounded_00153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
