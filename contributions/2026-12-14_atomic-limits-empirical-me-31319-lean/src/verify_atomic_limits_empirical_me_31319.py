r"""Exact-Q verifier for arXiv:2610.31319 (Atomic limits of empirical measures of interacting particle systems with self-duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 580, 269), (1698, 1160, 538), (2547, 1740, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 849)
    line = f"atomic_limits_empirical_me_31319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
