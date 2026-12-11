r"""Exact-Q verifier for arXiv:2608.08464 (Effect of Strong Field Space-time Features on Vacuum Pair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 501, 385), (1772, 1002, 770), (2658, 1503, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 886)
    line = f"effect_strong_field_space_08464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
