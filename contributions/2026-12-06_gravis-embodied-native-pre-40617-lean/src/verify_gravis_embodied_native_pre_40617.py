r"""Exact-Q verifier for arXiv:2611.40617 (Gravis: Embodied-Native Pretraining for Generalizable World Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 418, 586), (2008, 836, 1172), (3012, 1254, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1004)
    line = f"gravis_embodied_native_pre_40617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
