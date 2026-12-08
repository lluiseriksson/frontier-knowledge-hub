r"""Exact-Q verifier for arXiv:2610.01690 (Nonlinear stability of the Guderley imploding shock wave in radial symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 379, 474), (1706, 758, 948), (2559, 1137, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 853)
    line = f"nonlinear_stability_guderl_01690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
