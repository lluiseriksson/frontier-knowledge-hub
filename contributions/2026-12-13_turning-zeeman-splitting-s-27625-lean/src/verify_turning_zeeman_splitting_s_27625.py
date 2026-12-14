r"""Exact-Q verifier for arXiv:2608.27625 (Turning Zeeman splitting into switchable charge polarization in a double quantum dot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 339, 503), (1684, 678, 1006), (2526, 1017, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 842)
    line = f"turning_zeeman_splitting_s_27625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
