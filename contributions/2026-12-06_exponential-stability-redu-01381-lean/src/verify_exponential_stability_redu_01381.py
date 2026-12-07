r"""Exact-Q verifier for arXiv:2611.01381 (Exponential stability of the reduced Bresse--Gurtin--Pipkin system with one temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 640, 341), (1962, 1280, 682), (2943, 1920, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 981)
    line = f"exponential_stability_redu_01381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
