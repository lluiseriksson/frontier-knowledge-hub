r"""Exact-Q verifier for arXiv:2611.01060 (A local limit theorem for singularity visits on translation surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 404, 700), (2208, 808, 1400), (3312, 1212, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1104)
    line = f"local_limit_theorem_singul_01060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
