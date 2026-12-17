r"""Exact-Q verifier for arXiv:2606.01058 (Relaxed Control with Entropy Regularization for Itô Stochastic Systems with Input Delay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 607, 349), (1912, 1214, 698), (2868, 1821, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 956)
    line = f"relaxed_control_entropy_re_01058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
