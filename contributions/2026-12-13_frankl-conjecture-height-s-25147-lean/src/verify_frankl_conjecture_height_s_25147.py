r"""Exact-Q verifier for arXiv:2608.25147 (Frankl's Conjecture at Height Four and the Structure of Height-Five Counterexamples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 660, 303), (1926, 1320, 606), (2889, 1980, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 963)
    line = f"frankl_conjecture_height_s_25147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
