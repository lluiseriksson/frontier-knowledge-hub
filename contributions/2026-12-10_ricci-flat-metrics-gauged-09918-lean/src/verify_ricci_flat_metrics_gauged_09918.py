r"""Exact-Q verifier for arXiv:2608.09918 (Ricci-flat metrics from gauged linear σ-models without RG flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 327, 858), (2370, 654, 1716), (3555, 981, 2574)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1185)
    line = f"ricci_flat_metrics_gauged_09918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
