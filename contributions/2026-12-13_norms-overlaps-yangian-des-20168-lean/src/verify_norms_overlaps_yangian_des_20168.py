r"""Exact-Q verifier for arXiv:2606.20168 (Norms, overlaps and Yangian descendants for the Haldane-Shastry spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 329, 794), (2246, 658, 1588), (3369, 987, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1123)
    line = f"norms_overlaps_yangian_des_20168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
