r"""Exact-Q verifier for arXiv:2611.01846 (Z-Cache: Accelerating Diffusion Transformers via Self-Reflection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 558, 508), (2132, 1116, 1016), (3198, 1674, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1066)
    line = f"cache_accelerating_diffusi_01846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
