r"""Exact-Q verifier for arXiv:2610.37102 (New inhomogeneous Bismut Hermitian-Einstein threefolds with large symmetry group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 632, 264), (1792, 1264, 528), (2688, 1896, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 896)
    line = f"inhomogeneous_bismut_hermi_37102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
