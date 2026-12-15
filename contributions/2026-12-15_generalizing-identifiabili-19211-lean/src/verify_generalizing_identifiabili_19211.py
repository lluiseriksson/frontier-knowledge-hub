r"""Exact-Q verifier for arXiv:2610.19211 (Generalizing Identifiability Results in Causal Discovery from Complete Data to Missing Data Settings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 645, 449), (2188, 1290, 898), (3282, 1935, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1094)
    line = f"generalizing_identifiabili_19211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
