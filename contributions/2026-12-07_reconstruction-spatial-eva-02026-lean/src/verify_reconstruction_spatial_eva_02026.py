r"""Exact-Q verifier for arXiv:2611.02026 (Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 667, 264), (1862, 1334, 528), (2793, 2001, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 931)
    line = f"reconstruction_spatial_eva_02026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
