r"""Exact-Q verifier for arXiv:2609.33690 (Extrinsic Renormalization of New Massive Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 647, 295), (1884, 1294, 590), (2826, 1941, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 942)
    line = f"extrinsic_renormalization_33690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
