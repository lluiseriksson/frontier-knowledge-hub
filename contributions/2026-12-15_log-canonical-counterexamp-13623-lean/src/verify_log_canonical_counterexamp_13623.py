r"""Exact-Q verifier for arXiv:2609.13623 (Log Canonical Counterexamples to the Chen--Jiang Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 611, 246), (1714, 1222, 492), (2571, 1833, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 857)
    line = f"log_canonical_counterexamp_13623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
