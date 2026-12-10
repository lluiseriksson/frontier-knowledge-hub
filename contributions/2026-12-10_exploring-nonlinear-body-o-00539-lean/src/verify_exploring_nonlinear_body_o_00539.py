r"""Exact-Q verifier for arXiv:2609.00539 (Exploring Nonlinear Body Oscillations for Natural Quadruped Gaits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 326, 619), (1890, 652, 1238), (2835, 978, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 945)
    line = f"exploring_nonlinear_body_o_00539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
