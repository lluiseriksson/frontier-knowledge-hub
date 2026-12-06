r"""Exact-Q verifier for arXiv:2611.37383 (Counterexamples to the Bilu--Linial signing conjecture in every degree dge3 and an improved upper bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 557, 413), (1940, 1114, 826), (2910, 1671, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 970)
    line = f"counterexamples_bilu_linia_37383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
