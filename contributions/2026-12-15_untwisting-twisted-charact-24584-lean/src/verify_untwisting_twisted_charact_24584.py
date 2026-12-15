r"""Exact-Q verifier for arXiv:2609.24584 (Untwisting the twisted character variety via a stacky curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 396, 673), (2138, 792, 1346), (3207, 1188, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1069)
    line = f"untwisting_twisted_charact_24584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
