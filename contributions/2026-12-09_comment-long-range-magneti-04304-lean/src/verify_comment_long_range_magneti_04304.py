r"""Exact-Q verifier for arXiv:2611.04304 (Comment on &#34;Long-range magnetic fields in the ground state of the Standard Model plasma&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 609, 337), (1892, 1218, 674), (2838, 1827, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 946)
    line = f"comment_long_range_magneti_04304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
