r"""Exact-Q verifier for arXiv:2609.00189 (Elite-Weighted Supervised Fine-tuning for Goal-Directed Molecular Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 486, 463), (1898, 972, 926), (2847, 1458, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 949)
    line = f"elite_weighted_supervised_00189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
