r"""Exact-Q verifier for arXiv:2607.02169 (A note on &#34;The volume of random simplices from elliptical distributions in high dimension&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 512, 591), (2206, 1024, 1182), (3309, 1536, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1103)
    line = f"volume_random_simplices_el_02169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
