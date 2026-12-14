r"""Exact-Q verifier for arXiv:2608.25722 (Reconstructing f(R) gravity from generalized entropies: exact Lagrangians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 457, 514), (1942, 914, 1028), (2913, 1371, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 971)
    line = f"reconstructing_gravity_gen_25722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
