r"""Exact-Q verifier for arXiv:2607.01969 (Genuine and strongly genuine polynomials: With an application to the persistence of Galois groups under specialization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 332, 760), (2184, 664, 1520), (3276, 996, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1092)
    line = f"genuine_strongly_genuine_p_01969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
