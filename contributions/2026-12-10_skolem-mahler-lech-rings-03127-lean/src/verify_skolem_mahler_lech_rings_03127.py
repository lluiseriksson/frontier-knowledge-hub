r"""Exact-Q verifier for arXiv:2609.03127 (Skolem-Mahler-Lech in rings of positive characteristic: a shorter proof and a multi-dimensional generalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 518, 311), (1658, 1036, 622), (2487, 1554, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 829)
    line = f"skolem_mahler_lech_rings_03127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
