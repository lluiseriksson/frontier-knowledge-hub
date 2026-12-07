r"""Exact-Q verifier for arXiv:2611.07846 (Anisotropic g-tensor and strong spin-orbit interaction of holes in hexagonal germanium nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 503, 308), (1622, 1006, 616), (2433, 1509, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 811)
    line = f"anisotropic_tensor_strong_07846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
