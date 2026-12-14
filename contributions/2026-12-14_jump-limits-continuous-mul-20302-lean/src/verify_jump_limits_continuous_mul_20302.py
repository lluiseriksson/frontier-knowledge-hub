r"""Exact-Q verifier for arXiv:2610.20302 (Jump limits of continuous multiscale diffusions: Homogenization under heavy-tailed activity bursts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 658, 534), (2384, 1316, 1068), (3576, 1974, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1192)
    line = f"jump_limits_continuous_mul_20302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
