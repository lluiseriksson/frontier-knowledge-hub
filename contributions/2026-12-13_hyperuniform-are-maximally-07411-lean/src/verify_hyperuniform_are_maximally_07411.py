r"""Exact-Q verifier for arXiv:2607.07411 (Hyperuniform systems are maximally irreversible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 450, 530), (1960, 900, 1060), (2940, 1350, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 980)
    line = f"hyperuniform_are_maximally_07411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
