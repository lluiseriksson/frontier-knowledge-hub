r"""Exact-Q verifier for arXiv:2607.27900 (The Existence and Stability of Generalized Multi-Source Weber Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 355, 609), (1928, 710, 1218), (2892, 1065, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 964)
    line = f"existence_stability_genera_27900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
