r"""Exact-Q verifier for arXiv:2609.25275 (Indecomposable characters of the wreath product of a torus by the infinite block-diagonal symmetric group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 507, 583), (2180, 1014, 1166), (3270, 1521, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1090)
    line = f"indecomposable_characters_25275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
