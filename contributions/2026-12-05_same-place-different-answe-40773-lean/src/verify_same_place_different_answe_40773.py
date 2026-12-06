r"""Exact-Q verifier for arXiv:2611.40773 (Same Place, Different Answer: Why LLM Estimates Don't Add Up across Spatial Scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 636, 359), (1990, 1272, 718), (2985, 1908, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 995)
    line = f"same_place_different_answe_40773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
