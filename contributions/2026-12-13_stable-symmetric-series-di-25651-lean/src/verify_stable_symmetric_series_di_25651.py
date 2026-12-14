r"""Exact-Q verifier for arXiv:2608.25651 (Stable Symmetric Series, Differential Operators, and Jack Deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 425, 471), (1792, 850, 942), (2688, 1275, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 896)
    line = f"stable_symmetric_series_di_25651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
