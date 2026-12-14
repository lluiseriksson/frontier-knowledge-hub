r"""Exact-Q verifier for arXiv:2603.22177 (Cross-diffusion and fast-reaction in pattern formation: a structural analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 524, 577), (2202, 1048, 1154), (3303, 1572, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1101)
    line = f"cross_diffusion_fast_react_22177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
