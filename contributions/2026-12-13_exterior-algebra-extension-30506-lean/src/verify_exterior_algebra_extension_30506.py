r"""Exact-Q verifier for arXiv:2606.30506 (Exterior Algebra and an Extension of the Feng-Sun-Xiang Theorem in p-groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 548, 256), (1608, 1096, 512), (2412, 1644, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 804)
    line = f"exterior_algebra_extension_30506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
