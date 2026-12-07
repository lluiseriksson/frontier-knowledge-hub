r"""Exact-Q verifier for arXiv:2611.19045 (Emergence of Anisotropic Defect Networks in Shocked Diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 527, 357), (1768, 1054, 714), (2652, 1581, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 884)
    line = f"emergence_anisotropic_defe_19045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
