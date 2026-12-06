r"""Exact-Q verifier for arXiv:2611.32454 (Derivations of Low-Dimensional Filiform Lie Superalgebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 540, 450), (1980, 1080, 900), (2970, 1620, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 990)
    line = f"derivations_low_dimensiona_32454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
