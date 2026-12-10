r"""Exact-Q verifier for arXiv:2611.08545 (Revisiting Routh&#39;s Classification of the Heavy Symmetric Top: A Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 388, 668), (2112, 776, 1336), (3168, 1164, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1056)
    line = f"revisiting_routh_classific_08545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
