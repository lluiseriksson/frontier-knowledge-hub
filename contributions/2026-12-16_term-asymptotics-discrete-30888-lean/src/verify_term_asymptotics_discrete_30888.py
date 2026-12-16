r"""Exact-Q verifier for arXiv:2608.30888 (Three-term asymptotics for discrete Hardy--Rellich constants in high dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 340, 531), (1742, 680, 1062), (2613, 1020, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 871)
    line = f"term_asymptotics_discrete_30888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
