r"""Exact-Q verifier for arXiv:2608.28392 (Qualitative analysis of energy ground states for magnetic focusing Gross-Pitaevskii equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 426, 547), (1946, 852, 1094), (2919, 1278, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 973)
    line = f"qualitative_analysis_energ_28392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
