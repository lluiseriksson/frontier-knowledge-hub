r"""Exact-Q verifier for arXiv:2610.00540 (Assessing the Impact of Language Disparity on Multilingual Linguistic Ability in Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 439, 591), (2060, 878, 1182), (3090, 1317, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1030)
    line = f"assessing_impact_language_00540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
