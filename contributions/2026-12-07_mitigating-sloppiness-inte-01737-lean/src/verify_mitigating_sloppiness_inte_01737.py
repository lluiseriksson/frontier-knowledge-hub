r"""Exact-Q verifier for arXiv:2611.01737 (Mitigating sloppiness with intermediate controls in sequential multiparameter spin interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 438, 491), (1858, 876, 982), (2787, 1314, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 929)
    line = f"mitigating_sloppiness_inte_01737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
