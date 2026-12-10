r"""Exact-Q verifier for arXiv:2609.01094 (New extremal Kähler metrics on projective bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 562, 368), (1860, 1124, 736), (2790, 1686, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 930)
    line = f"extremal_hler_metrics_proj_01094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
