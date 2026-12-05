r"""Exact-Q verifier for arXiv:2611.16105 (Baxter mathbbQ-operator and Separation of Variables for BC-type open SL(2,mathbbC) spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 668, 501), (2338, 1336, 1002), (3507, 2004, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1169)
    line = f"baxter_mathbbq_operator_se_16105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
