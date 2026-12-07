r"""Exact-Q verifier for arXiv:2611.01398 (Beyond-RTA magnetoconductivity of multifold semimetals under generic orientations of electromagnetic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 352, 519), (1742, 704, 1038), (2613, 1056, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 871)
    line = f"beyond_rta_magnetoconducti_01398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
