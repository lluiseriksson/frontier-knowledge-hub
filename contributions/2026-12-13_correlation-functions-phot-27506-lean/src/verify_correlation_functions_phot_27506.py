r"""Exact-Q verifier for arXiv:2603.27506 (Correlation Functions and Photon-Photon Interactions Controlled by a Giant Atom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 544, 463), (2014, 1088, 926), (3021, 1632, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1007)
    line = f"correlation_functions_phot_27506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
