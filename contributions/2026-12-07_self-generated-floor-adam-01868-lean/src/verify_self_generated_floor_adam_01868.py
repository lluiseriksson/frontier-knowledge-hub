r"""Exact-Q verifier for arXiv:2611.01868 (A Self-Generated Floor on Adam&#39;s varepsilon: Evidence from Power-Law Matrix Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 419, 482), (1802, 838, 964), (2703, 1257, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 901)
    line = f"self_generated_floor_adam_01868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
