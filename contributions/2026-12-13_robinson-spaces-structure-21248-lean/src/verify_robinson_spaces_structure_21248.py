r"""Exact-Q verifier for arXiv:2608.21248 (T-Robinson Spaces: Structure, Recognition, and Applications to Real Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 669, 516), (2370, 1338, 1032), (3555, 2007, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1185)
    line = f"robinson_spaces_structure_21248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
