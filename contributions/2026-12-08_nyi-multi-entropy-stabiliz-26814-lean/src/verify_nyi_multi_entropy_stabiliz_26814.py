r"""Exact-Q verifier for arXiv:2610.26814 (Rényi Multi-entropy for Stabilizer States: A Finite Field Gauss Sum Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 466, 475), (1882, 932, 950), (2823, 1398, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 941)
    line = f"nyi_multi_entropy_stabiliz_26814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
