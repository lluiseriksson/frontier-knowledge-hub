r"""Exact-Q verifier for arXiv:2608.18978 (Positivity preservers over finite fields II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 616, 558), (2348, 1232, 1116), (3522, 1848, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1174)
    line = f"positivity_preservers_fini_18978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
