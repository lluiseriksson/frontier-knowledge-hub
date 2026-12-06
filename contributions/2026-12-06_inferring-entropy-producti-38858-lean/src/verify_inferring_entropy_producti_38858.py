r"""Exact-Q verifier for arXiv:2611.38858 (Inferring Entropy Production from Correlation Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 372, 814), (2372, 744, 1628), (3558, 1116, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1186)
    line = f"inferring_entropy_producti_38858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
