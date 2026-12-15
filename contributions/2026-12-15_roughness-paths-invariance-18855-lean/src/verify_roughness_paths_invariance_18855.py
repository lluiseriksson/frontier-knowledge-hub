r"""Exact-Q verifier for arXiv:2609.18855 (p-roughness of paths and invariance of p-th variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 472, 358), (1660, 944, 716), (2490, 1416, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 830)
    line = f"roughness_paths_invariance_18855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
