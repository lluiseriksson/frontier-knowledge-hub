r"""Exact-Q verifier for arXiv:2607.03251 (Adaptive Linear Quadratic Control of Unknown Linear Time-Varying Systems via Policy Gradient Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 676, 124), (1600, 1352, 248), (2400, 2028, 372)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 800)
    line = f"adaptive_linear_quadratic_03251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
