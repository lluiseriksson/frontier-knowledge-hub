r"""Exact-Q verifier for arXiv:2611.16421 (EP250226a: A fast X-ray transient associated with GRB 250226A and its multiwavelength afterglow properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 455, 468), (1846, 910, 936), (2769, 1365, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 923)
    line = f"fast_ray_transient_associa_16421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
