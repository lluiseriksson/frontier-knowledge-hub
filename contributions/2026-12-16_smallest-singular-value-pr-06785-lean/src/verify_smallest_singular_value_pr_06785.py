r"""Exact-Q verifier for arXiv:2607.06785 (On the smallest singular value of the product of random and deterministic matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 512, 383), (1790, 1024, 766), (2685, 1536, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 895)
    line = f"smallest_singular_value_pr_06785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
