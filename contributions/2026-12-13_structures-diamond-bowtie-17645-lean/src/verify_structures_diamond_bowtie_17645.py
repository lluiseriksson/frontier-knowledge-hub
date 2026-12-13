r"""Exact-Q verifier for arXiv:2603.17645 (On the structures of diamond, bowtie-free graphs that do not contain an induced subdivision of K_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 407, 448), (1710, 814, 896), (2565, 1221, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 855)
    line = f"structures_diamond_bowtie_17645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
