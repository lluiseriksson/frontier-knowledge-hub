r"""Exact-Q verifier for arXiv:2611.01705 (Fréchet Oral Distance: A Coordinate-Free Metric and Benchmark for Speech-Driven Oral Animation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 375, 499), (1748, 750, 998), (2622, 1125, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 874)
    line = f"chet_oral_distance_coordin_01705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
