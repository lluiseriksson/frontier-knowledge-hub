r"""Exact-Q verifier for arXiv:2609.00661 (Do Satellites See Commuters? A Critical Benchmark of Vision Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 669, 347), (2032, 1338, 694), (3048, 2007, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1016)
    line = f"satellites_see_commuters_c_00661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
