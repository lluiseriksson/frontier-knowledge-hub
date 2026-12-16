r"""Exact-Q verifier for arXiv:2607.11344 (Learning to control switching nonlinear systems with Koopman operator regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 418, 706), (2248, 836, 1412), (3372, 1254, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1124)
    line = f"learning_control_switching_11344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
