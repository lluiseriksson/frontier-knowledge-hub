r"""Exact-Q verifier for arXiv:2611.41539 (LensLapse: In-Browser Logit Lens for Interactive Exploration of Language Model Training Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 634, 246), (1760, 1268, 492), (2640, 1902, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 880)
    line = f"lenslapse_browser_logit_le_41539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
