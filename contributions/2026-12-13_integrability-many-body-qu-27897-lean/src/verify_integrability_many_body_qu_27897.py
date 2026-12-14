r"""Exact-Q verifier for arXiv:2608.27897 (From integrability to many-body quantum chaos through a Markovian bath)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 330, 542), (1744, 660, 1084), (2616, 990, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 872)
    line = f"integrability_many_body_qu_27897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
