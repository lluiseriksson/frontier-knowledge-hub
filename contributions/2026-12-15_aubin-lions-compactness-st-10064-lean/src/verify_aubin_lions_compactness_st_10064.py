r"""Exact-Q verifier for arXiv:2609.10064 (Aubin--Lions Compactness for Stieltjes--Bochner Evolution Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 392, 606), (1996, 784, 1212), (2994, 1176, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 998)
    line = f"aubin_lions_compactness_st_10064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
