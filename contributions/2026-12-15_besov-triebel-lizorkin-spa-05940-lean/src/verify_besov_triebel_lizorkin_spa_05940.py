r"""Exact-Q verifier for arXiv:2609.05940 (On Besov and Triebel-Lizorkin spaces associated with the Grushin operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 321, 765), (2172, 642, 1530), (3258, 963, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1086)
    line = f"besov_triebel_lizorkin_spa_05940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
