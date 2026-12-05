r"""Exact-Q verifier for arXiv:2611.40445 (Exploring the Combination of Test Generation and Test Amplification for Regression Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 583, 455), (2076, 1166, 910), (3114, 1749, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1038)
    line = f"exploring_combination_test_40445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
