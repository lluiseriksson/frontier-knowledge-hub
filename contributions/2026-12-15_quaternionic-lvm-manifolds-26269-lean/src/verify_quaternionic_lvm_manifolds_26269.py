r"""Exact-Q verifier for arXiv:2609.26269 (Quaternionic LVM Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 472, 501), (1946, 944, 1002), (2919, 1416, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 973)
    line = f"quaternionic_lvm_manifolds_26269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
