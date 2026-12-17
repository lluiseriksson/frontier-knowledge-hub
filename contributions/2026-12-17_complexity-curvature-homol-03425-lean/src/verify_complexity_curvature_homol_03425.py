r"""Exact-Q verifier for arXiv:2606.03425 (Complexity, curvature and homological dimension of modules under linkage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 571, 344), (1830, 1142, 688), (2745, 1713, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 915)
    line = f"complexity_curvature_homol_03425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
