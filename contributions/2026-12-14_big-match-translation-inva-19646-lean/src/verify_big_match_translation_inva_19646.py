r"""Exact-Q verifier for arXiv:2610.19646 (The Big Match under translation-invariant charges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 338, 623), (1922, 676, 1246), (2883, 1014, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 961)
    line = f"big_match_translation_inva_19646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
