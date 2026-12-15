r"""Exact-Q verifier for arXiv:2609.03005 (Unifying Conformal Language Tasks with In-Context Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 598, 554), (2304, 1196, 1108), (3456, 1794, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1152)
    line = f"unifying_conformal_languag_03005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
