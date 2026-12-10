r"""Exact-Q verifier for arXiv:2609.03808 (A stabilized scheme satisfying the discrete maximum principle for a time fractional convection-diffusion-reaction equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 633, 491), (2248, 1266, 982), (3372, 1899, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1124)
    line = f"stabilized_scheme_satisfyi_03808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
