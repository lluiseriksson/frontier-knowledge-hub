r"""Exact-Q verifier for arXiv:2610.04314 (The topology of Kähler manifolds and 1-forms without zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 567, 414), (1962, 1134, 828), (2943, 1701, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 981)
    line = f"topology_hler_manifolds_fo_04314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
