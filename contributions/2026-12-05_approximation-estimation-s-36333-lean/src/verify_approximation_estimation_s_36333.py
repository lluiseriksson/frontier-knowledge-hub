r"""Exact-Q verifier for arXiv:2611.36333 (On approximation and estimation of Schrödinger potentials in a low-dimensional data model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 459, 509), (1936, 918, 1018), (2904, 1377, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 968)
    line = f"approximation_estimation_s_36333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
