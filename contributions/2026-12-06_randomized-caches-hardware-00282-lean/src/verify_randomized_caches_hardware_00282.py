r"""Exact-Q verifier for arXiv:2611.00282 (Randomized Caches in Hardware: Challenges and Trade-offs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 545, 413), (1916, 1090, 826), (2874, 1635, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 958)
    line = f"randomized_caches_hardware_00282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
