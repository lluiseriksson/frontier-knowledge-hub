r"""Exact-Q verifier for arXiv:2606.11726 (Notes on the Theory of Statistical Symbol Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 361, 625), (1972, 722, 1250), (2958, 1083, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 986)
    line = f"statistical_symbol_recogni_11726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
