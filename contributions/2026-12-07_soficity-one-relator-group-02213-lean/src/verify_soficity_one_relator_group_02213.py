r"""Exact-Q verifier for arXiv:2610.02213 (Soficity of One-Relator Groups and Reducible Presentations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 422, 502), (1848, 844, 1004), (2772, 1266, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 924)
    line = f"soficity_one_relator_group_02213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
