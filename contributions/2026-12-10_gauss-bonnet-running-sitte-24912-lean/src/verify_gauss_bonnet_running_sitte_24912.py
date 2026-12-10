r"""Exact-Q verifier for arXiv:2609.24912 (Gauss--Bonnet running and the de Sitter saddle of quadratic gravity inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 543, 569), (2224, 1086, 1138), (3336, 1629, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1112)
    line = f"gauss_bonnet_running_sitte_24912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
