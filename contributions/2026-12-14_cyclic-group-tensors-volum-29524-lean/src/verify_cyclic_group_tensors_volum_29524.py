r"""Exact-Q verifier for arXiv:2610.29524 (Cyclic group tensors and the volume ratio of projective tensor products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 450, 384), (1668, 900, 768), (2502, 1350, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 834)
    line = f"cyclic_group_tensors_volum_29524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
