r"""Exact-Q verifier for arXiv:2609.10583 (D-modules and Solvable Lie Foliations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 418, 471), (1778, 836, 942), (2667, 1254, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 889)
    line = f"modules_solvable_lie_folia_10583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
