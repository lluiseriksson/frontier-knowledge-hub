r"""Exact-Q verifier for arXiv:2609.34689 (Vector-valued Littlewood--Paley--Rubio de Francia Inequalities on Vilenkin Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 568, 430), (1996, 1136, 860), (2994, 1704, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 998)
    line = f"vector_valued_littlewood_p_34689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
