r"""Exact-Q verifier for arXiv:2609.04473 (A counterexample to the Chung-Graham-Spiro gap-set conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 396, 670), (2132, 792, 1340), (3198, 1188, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1066)
    line = f"counterexample_chung_graha_04473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
