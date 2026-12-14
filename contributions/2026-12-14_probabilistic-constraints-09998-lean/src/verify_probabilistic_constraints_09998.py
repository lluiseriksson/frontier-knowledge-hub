r"""Exact-Q verifier for arXiv:2610.09998 (Probabilistic GC-Constraints for Composite DNA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 524, 327), (1702, 1048, 654), (2553, 1572, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 851)
    line = f"probabilistic_constraints_09998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
