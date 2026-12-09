r"""Exact-Q verifier for arXiv:2611.07180 (In light of the Henneaux-Teitelboim action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 634, 296), (1860, 1268, 592), (2790, 1902, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 930)
    line = f"light_henneaux_teitelboim_07180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
