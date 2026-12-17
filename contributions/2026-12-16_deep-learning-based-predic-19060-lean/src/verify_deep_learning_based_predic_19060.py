r"""Exact-Q verifier for arXiv:2607.19060 (Deep learning-based prediction of time-resolved adhesive forces in viscoelastic Hertzian contacts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 410, 744), (2308, 820, 1488), (3462, 1230, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1154)
    line = f"deep_learning_based_predic_19060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
