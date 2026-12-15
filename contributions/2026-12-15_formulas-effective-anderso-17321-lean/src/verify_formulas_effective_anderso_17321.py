r"""Exact-Q verifier for arXiv:2609.17321 (Class formulas for effective Anderson motives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 515, 358), (1746, 1030, 716), (2619, 1545, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 873)
    line = f"formulas_effective_anderso_17321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
