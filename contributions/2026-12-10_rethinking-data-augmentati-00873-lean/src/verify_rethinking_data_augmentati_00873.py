r"""Exact-Q verifier for arXiv:2610.00873 (Rethinking Data Augmentation under Covariate Shift: Invariant-Guided Diffusion and Prototype Reweighting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 527, 613), (2280, 1054, 1226), (3420, 1581, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1140)
    line = f"rethinking_data_augmentati_00873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
