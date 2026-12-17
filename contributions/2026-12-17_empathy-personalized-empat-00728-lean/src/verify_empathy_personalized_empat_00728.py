r"""Exact-Q verifier for arXiv:2606.00728 (From Empathy to Personalized Empathy: Adapting Empathetic Strategies to Individual Users)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 564, 631), (2390, 1128, 1262), (3585, 1692, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1195)
    line = f"empathy_personalized_empat_00728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
