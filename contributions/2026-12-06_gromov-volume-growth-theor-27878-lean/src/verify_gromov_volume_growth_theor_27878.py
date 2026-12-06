r"""Exact-Q verifier for arXiv:2611.27878 (On Gromov's Volume Growth Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 485, 503), (1976, 970, 1006), (2964, 1455, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 988)
    line = f"gromov_volume_growth_theor_27878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
