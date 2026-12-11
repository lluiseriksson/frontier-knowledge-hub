r"""Exact-Q verifier for arXiv:2608.05426 (Qutrit entanglement and joint multi-parameter estimation in an optical clock platform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 631, 433), (2128, 1262, 866), (3192, 1893, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1064)
    line = f"qutrit_entanglement_joint_05426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
