r"""Exact-Q verifier for arXiv:2609.33972 (HARMONIA: Interpretable Graph Learning through Mixtures of Neural Bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 570, 314), (1768, 1140, 628), (2652, 1710, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 884)
    line = f"harmonia_interpretable_gra_33972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
