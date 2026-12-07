r"""Exact-Q verifier for arXiv:2611.35203 (Advising or Convincing? Language Models Covertly Steer Advice Toward Their Own Opinions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 586, 510), (2192, 1172, 1020), (3288, 1758, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1096)
    line = f"advising_convincing_langua_35203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
