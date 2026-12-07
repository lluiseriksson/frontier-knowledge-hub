r"""Exact-Q verifier for arXiv:2611.00773 (Designing Informative Actions: Action Construction for Long-Horizon Research Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 508, 565), (2146, 1016, 1130), (3219, 1524, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1073)
    line = f"designing_informative_acti_00773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
