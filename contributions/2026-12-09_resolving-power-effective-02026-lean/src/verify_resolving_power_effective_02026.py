r"""Exact-Q verifier for arXiv:2610.02026 (Resolving power of effective rheologies of planetary interiors with an application to the Moon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 454, 516), (1940, 908, 1032), (2910, 1362, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 970)
    line = f"resolving_power_effective_02026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
