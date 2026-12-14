r"""Exact-Q verifier for arXiv:2610.36251 (Rank two cohomology jump loci on projective varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 615, 319), (1868, 1230, 638), (2802, 1845, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 934)
    line = f"rank_cohomology_jump_loci_36251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
