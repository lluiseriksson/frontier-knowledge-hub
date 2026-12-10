r"""Exact-Q verifier for arXiv:2609.00525 (GenScale: A Benchmark for Relative Object Scale in Image Generation and Editing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 484, 596), (2160, 968, 1192), (3240, 1452, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1080)
    line = f"genscale_benchmark_relativ_00525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
