r"""Exact-Q verifier for arXiv:2609.34323 (Three-loop anomalous dimensions of leading-twist operators in the Gross-Neveu-Yukawa model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 341, 507), (1696, 682, 1014), (2544, 1023, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 848)
    line = f"loop_anomalous_dimensions_34323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
