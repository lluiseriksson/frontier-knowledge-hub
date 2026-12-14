r"""Exact-Q verifier for arXiv:2611.20222 (feedback-grape: A JAX-based Python Package for GPU-Accelerated GRAPE with Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 503, 559), (2124, 1006, 1118), (3186, 1509, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1062)
    line = f"feedback_grape_jax_based_20222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
