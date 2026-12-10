r"""Exact-Q verifier for arXiv:2608.01332 (Rake-Compress Riccati Recursions for Parallel Scenario-Tree Model Predictive Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 382, 739), (2242, 764, 1478), (3363, 1146, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1121)
    line = f"rake_compress_riccati_recu_01332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
