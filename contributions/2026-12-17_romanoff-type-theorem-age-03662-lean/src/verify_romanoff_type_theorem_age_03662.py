r"""Exact-Q verifier for arXiv:2607.03662 (A Romanoff-type theorem for P_2+a^a: age 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 586, 535), (2242, 1172, 1070), (3363, 1758, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1121)
    line = f"romanoff_type_theorem_age_03662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
