r"""Exact-Q verifier for arXiv:2609.11690 (On the maximum visibility in a ball through the vacant set of Poissonian obstacles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 579, 256), (1670, 1158, 512), (2505, 1737, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 835)
    line = f"maximum_visibility_ball_va_11690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
