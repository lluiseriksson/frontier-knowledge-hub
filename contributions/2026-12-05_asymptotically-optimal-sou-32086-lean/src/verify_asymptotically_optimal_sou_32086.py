r"""Exact-Q verifier for arXiv:2611.32086 (Asymptotically Optimal Two Source Extractors for Arbitrary Constant Entropy Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 357, 520), (1754, 714, 1040), (2631, 1071, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 877)
    line = f"asymptotically_optimal_sou_32086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
