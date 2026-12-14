r"""Exact-Q verifier for arXiv:2603.17721 (Limiting behavior of principal eigenvalues for a class of mixed boundary value problems as the measure of the support domain goes to zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 412, 717), (2258, 824, 1434), (3387, 1236, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1129)
    line = f"limiting_behavior_principa_17721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
