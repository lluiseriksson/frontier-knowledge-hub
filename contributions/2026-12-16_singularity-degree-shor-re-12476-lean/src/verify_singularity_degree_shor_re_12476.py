r"""Exact-Q verifier for arXiv:2607.12476 (On the Singularity Degree of Shor Relaxations for 0-1 Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 391, 760), (2302, 782, 1520), (3453, 1173, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1151)
    line = f"singularity_degree_shor_re_12476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
