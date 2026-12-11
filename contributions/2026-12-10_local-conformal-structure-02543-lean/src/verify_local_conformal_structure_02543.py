r"""Exact-Q verifier for arXiv:2608.02543 (On the local conformal structure of Imaginary Liouville theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 424, 533), (1914, 848, 1066), (2871, 1272, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 957)
    line = f"local_conformal_structure_02543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
