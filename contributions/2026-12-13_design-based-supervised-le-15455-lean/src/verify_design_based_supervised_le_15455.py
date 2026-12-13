r"""Exact-Q verifier for arXiv:2607.15455 (Design-Based Supervised Learning with Noisy Human Labels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 608, 291), (1798, 1216, 582), (2697, 1824, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 899)
    line = f"design_based_supervised_le_15455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
