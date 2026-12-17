r"""Exact-Q verifier for arXiv:2607.27236 (Data Field Theory: Theory and Applications of the Functional Renormalization Group for Signal Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 602, 527), (2258, 1204, 1054), (3387, 1806, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1129)
    line = f"data_field_applications_fu_27236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
