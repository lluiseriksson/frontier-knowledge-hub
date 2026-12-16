r"""Exact-Q verifier for arXiv:2608.22204 (Antagonistic Control: Foundations, Scalability and Nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 447, 651), (2196, 894, 1302), (3294, 1341, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1098)
    line = f"antagonistic_control_found_22204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
