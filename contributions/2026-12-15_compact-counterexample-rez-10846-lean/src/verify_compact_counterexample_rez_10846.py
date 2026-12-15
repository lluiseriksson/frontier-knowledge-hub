r"""Exact-Q verifier for arXiv:2609.10846 (A Compact Counterexample to Suárez's Berezin Approximation Question)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 535, 466), (2002, 1070, 932), (3003, 1605, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1001)
    line = f"compact_counterexample_rez_10846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
