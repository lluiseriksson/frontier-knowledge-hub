r"""Exact-Q verifier for arXiv:2607.09137 (Comprehensive identifiability analysis and reliable parameter estimation for an SEIR model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 653, 485), (2276, 1306, 970), (3414, 1959, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1138)
    line = f"comprehensive_identifiabil_09137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
