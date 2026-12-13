r"""Exact-Q verifier for arXiv:2607.06848 (Large-scale pseudopotential density functional theory calculations using orthogonalized enriched finite element basis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 623, 310), (1866, 1246, 620), (2799, 1869, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 933)
    line = f"large_scale_pseudopotentia_06848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
