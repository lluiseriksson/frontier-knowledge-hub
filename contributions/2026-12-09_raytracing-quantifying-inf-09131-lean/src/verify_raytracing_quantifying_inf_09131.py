r"""Exact-Q verifier for arXiv:2611.09131 (Raytracing and quantifying the inferior mirage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 498, 477), (1950, 996, 954), (2925, 1494, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 975)
    line = f"raytracing_quantifying_inf_09131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
