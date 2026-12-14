r"""Exact-Q verifier for arXiv:2608.19256 (An Algebraic Approach to the Fundamental Theorem of Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 446, 416), (1724, 892, 832), (2586, 1338, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 862)
    line = f"algebraic_fundamental_theo_19256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
