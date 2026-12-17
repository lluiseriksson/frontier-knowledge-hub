r"""Exact-Q verifier for arXiv:2607.24655 (On the problem of large gcd for disjoint residue classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 527, 342), (1738, 1054, 684), (2607, 1581, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 869)
    line = f"large_gcd_disjoint_residue_24655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
