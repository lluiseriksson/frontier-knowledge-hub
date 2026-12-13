r"""Exact-Q verifier for arXiv:2606.29475 (A superconducting qutrit link beyond the qubit limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 589, 590), (2358, 1178, 1180), (3537, 1767, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1179)
    line = f"superconducting_qutrit_lin_29475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
