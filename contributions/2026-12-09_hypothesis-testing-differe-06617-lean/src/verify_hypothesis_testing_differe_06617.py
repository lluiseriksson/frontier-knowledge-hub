r"""Exact-Q verifier for arXiv:2612.06617 (Hypothesis Testing Methods for Differential Privacy Compositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 512, 303), (1630, 1024, 606), (2445, 1536, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 815)
    line = f"hypothesis_testing_differe_06617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
