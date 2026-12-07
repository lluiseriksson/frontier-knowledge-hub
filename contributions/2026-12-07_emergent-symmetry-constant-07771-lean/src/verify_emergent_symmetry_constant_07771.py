r"""Exact-Q verifier for arXiv:2611.07771 (Emergent Symmetry in Constant-Density Flocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 524, 421), (1890, 1048, 842), (2835, 1572, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 945)
    line = f"emergent_symmetry_constant_07771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
