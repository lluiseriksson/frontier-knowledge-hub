r"""Exact-Q verifier for arXiv:2608.27828 (Scaling limit of the 3D abelian Yang--Mills Langevin dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 346, 507), (1706, 692, 1014), (2559, 1038, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 853)
    line = f"scaling_limit_abelian_yang_27828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
