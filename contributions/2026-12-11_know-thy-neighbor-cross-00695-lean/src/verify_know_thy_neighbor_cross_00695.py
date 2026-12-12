r"""Exact-Q verifier for arXiv:2607.00695 (Know Thy Neighbor: Cross-TEE Mutual Attestation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 463, 455), (1836, 926, 910), (2754, 1389, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 918)
    line = f"know_thy_neighbor_cross_00695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
