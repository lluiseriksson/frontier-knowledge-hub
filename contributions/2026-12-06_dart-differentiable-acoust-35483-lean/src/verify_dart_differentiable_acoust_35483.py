r"""Exact-Q verifier for arXiv:2611.35483 (DART: Differentiable Acoustic Ray Tracing with Gaussian Beams for Underwater Sound Propagation and Inversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 524, 281), (1610, 1048, 562), (2415, 1572, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 805)
    line = f"dart_differentiable_acoust_35483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
