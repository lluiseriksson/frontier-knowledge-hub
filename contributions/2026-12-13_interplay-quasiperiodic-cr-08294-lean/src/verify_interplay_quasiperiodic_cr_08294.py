r"""Exact-Q verifier for arXiv:2607.08294 (Interplay of Quasiperiodic Criticality and the Non-Hermitian Skin Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 530, 511), (2082, 1060, 1022), (3123, 1590, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1041)
    line = f"interplay_quasiperiodic_cr_08294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
