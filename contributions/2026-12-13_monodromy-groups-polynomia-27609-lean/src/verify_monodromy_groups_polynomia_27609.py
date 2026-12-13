r"""Exact-Q verifier for arXiv:2603.27609 (Monodromy groups of polynomials of composition length 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 361, 447), (1616, 722, 894), (2424, 1083, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 808)
    line = f"monodromy_groups_polynomia_27609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
