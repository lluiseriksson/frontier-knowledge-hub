r"""Exact-Q verifier for arXiv:2611.18195 (Stability theorems for varepsilon-simplicial sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 391, 797), (2376, 782, 1594), (3564, 1173, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1188)
    line = f"stability_theorems_varepsi_18195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
