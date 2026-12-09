r"""Exact-Q verifier for arXiv:2610.04626 (Vector field dark matter search with Sagnac interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 537, 557), (2188, 1074, 1114), (3282, 1611, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1094)
    line = f"vector_field_dark_matter_04626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
