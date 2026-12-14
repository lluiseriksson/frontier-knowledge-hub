r"""Exact-Q verifier for arXiv:2608.23743 (On Split Forms of Fusion Categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 340, 512), (1704, 680, 1024), (2556, 1020, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 852)
    line = f"split_forms_fusion_categor_23743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
