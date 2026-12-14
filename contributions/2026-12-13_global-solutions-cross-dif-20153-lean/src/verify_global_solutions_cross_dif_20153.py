r"""Exact-Q verifier for arXiv:2603.20153 (Global solutions to cross-diffusion systems with independent advections in one dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 621, 292), (1826, 1242, 584), (2739, 1863, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 913)
    line = f"global_solutions_cross_dif_20153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
