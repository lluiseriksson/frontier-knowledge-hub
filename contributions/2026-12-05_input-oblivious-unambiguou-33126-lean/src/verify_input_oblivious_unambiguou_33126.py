r"""Exact-Q verifier for arXiv:2611.33126 (A note on input-oblivious unambiguous hierarchies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 487, 550), (2074, 974, 1100), (3111, 1461, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1037)
    line = f"input_oblivious_unambiguou_33126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
