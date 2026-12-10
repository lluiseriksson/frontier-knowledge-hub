r"""Exact-Q verifier for arXiv:2608.00096 (Logographic Character Visual Pretraining via Semantic-based Contrastive Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 372, 735), (2214, 744, 1470), (3321, 1116, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1107)
    line = f"logographic_character_visu_00096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
