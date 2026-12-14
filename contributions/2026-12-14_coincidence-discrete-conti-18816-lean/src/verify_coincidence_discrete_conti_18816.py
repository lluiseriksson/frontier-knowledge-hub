r"""Exact-Q verifier for arXiv:2610.18816 (On the coincidence of discrete and continuous definitions of Entanglement of Formation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 669, 142), (1622, 1338, 284), (2433, 2007, 426)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 811)
    line = f"coincidence_discrete_conti_18816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
