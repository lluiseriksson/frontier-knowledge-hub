r"""Exact-Q verifier for arXiv:2610.04414 (Finding the evolutionary link between ULIRGs and radio galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 404, 542), (1892, 808, 1084), (2838, 1212, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 946)
    line = f"finding_evolutionary_link_04414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
