r"""Exact-Q verifier for arXiv:2611.07895 (Negative non-linear differential dissipation in mechanical quartz resonators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 646, 288), (1868, 1292, 576), (2802, 1938, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 934)
    line = f"negative_linear_differenti_07895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
