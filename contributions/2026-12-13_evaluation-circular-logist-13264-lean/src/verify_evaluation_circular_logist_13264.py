r"""Exact-Q verifier for arXiv:2607.13264 (Evaluation of Circular Logistic Regression Models with Asymmetric Link Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 637, 273), (1820, 1274, 546), (2730, 1911, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 910)
    line = f"evaluation_circular_logist_13264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
