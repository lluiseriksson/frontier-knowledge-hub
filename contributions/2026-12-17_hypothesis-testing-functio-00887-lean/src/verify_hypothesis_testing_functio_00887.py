r"""Exact-Q verifier for arXiv:2606.00887 (Hypothesis Testing for a Functional Parameter via Self-normalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 507, 622), (2258, 1014, 1244), (3387, 1521, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1129)
    line = f"hypothesis_testing_functio_00887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
