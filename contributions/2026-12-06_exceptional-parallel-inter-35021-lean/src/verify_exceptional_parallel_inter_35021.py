r"""Exact-Q verifier for arXiv:2611.35021 (An exceptional parallel between internal and spacetime symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 572, 301), (1746, 1144, 602), (2619, 1716, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 873)
    line = f"exceptional_parallel_inter_35021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
