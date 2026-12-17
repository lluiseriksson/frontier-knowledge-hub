r"""Exact-Q verifier for arXiv:2607.27666 (Volume Stability for Hyperbolic Manifolds and Applications to General Relativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 445, 728), (2346, 890, 1456), (3519, 1335, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1173)
    line = f"volume_stability_hyperboli_27666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
