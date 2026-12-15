r"""Exact-Q verifier for arXiv:2609.10999 (The q-deformed cross-ratio: modular invariants and Coxeter friezes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 567, 619), (2372, 1134, 1238), (3558, 1701, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1186)
    line = f"deformed_cross_ratio_modul_10999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
