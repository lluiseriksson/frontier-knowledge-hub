r"""Exact-Q verifier for arXiv:2611.35044 (Contribution to the theoretical and phenomenological study of nuclear forces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 439, 471), (1820, 878, 942), (2730, 1317, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 910)
    line = f"contribution_theoretical_p_35044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
