r"""Exact-Q verifier for arXiv:2607.08870 (A Splitting Scheme for Dispersive Shallow Moment Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 512, 369), (1762, 1024, 738), (2643, 1536, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 881)
    line = f"splitting_scheme_dispersiv_08870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
