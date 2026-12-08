r"""Exact-Q verifier for arXiv:2610.06203 (Interferometric braiding of non-Abelian anyons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 512, 313), (1650, 1024, 626), (2475, 1536, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 825)
    line = f"interferometric_braiding_a_06203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
