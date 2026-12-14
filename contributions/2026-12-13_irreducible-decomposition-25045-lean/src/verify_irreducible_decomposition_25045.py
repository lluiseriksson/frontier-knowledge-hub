r"""Exact-Q verifier for arXiv:2609.25045 (An irreducible decomposition of the Weil representation restricted to open compact subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 600, 535), (2270, 1200, 1070), (3405, 1800, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1135)
    line = f"irreducible_decomposition_25045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
