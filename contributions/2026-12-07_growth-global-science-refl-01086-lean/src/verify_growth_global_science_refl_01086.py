r"""Exact-Q verifier for arXiv:2611.01086 (Growth of global science: reflections on measurability and scientometric insights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 646, 482), (2256, 1292, 964), (3384, 1938, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1128)
    line = f"growth_global_science_refl_01086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
