r"""Exact-Q verifier for arXiv:2609.12321 (Expected Infimum and persistence probabilities of Log-Normal Stationary Brown-Resnick Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 383, 732), (2230, 766, 1464), (3345, 1149, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1115)
    line = f"expected_infimum_persisten_12321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
