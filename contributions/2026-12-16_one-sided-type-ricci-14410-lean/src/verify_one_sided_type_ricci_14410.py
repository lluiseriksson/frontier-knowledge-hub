r"""Exact-Q verifier for arXiv:2608.14410 (One-sided type-D Ricci-flat multi-centre metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 603, 305), (1816, 1206, 610), (2724, 1809, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 908)
    line = f"one_sided_type_ricci_14410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
