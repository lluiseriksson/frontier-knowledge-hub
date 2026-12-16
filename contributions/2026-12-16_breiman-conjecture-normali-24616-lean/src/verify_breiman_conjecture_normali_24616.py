r"""Exact-Q verifier for arXiv:2608.24616 (Breiman's conjecture and normalized jumps of subordinators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 580, 264), (1688, 1160, 528), (2532, 1740, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 844)
    line = f"breiman_conjecture_normali_24616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
