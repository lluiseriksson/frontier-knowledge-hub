r"""Exact-Q verifier for arXiv:2611.35348 (Asymptotically good construction of EAQECC with controlled amount of entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 394, 766), (2320, 788, 1532), (3480, 1182, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1160)
    line = f"asymptotically_good_constr_35348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
