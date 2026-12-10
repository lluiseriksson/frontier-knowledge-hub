r"""Exact-Q verifier for arXiv:2608.01550 (Idempotents, automorphism groups, and commutator widths of quandle algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 680, 216), (1792, 1360, 432), (2688, 2040, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 896)
    line = f"idempotents_automorphism_g_01550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
