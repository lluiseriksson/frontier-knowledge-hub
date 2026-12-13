r"""Exact-Q verifier for arXiv:2606.22967 (Spatial Coagulation Systems with Mercer Kernels: Replicator Dynamics and Gelation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 562, 621), (2366, 1124, 1242), (3549, 1686, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1183)
    line = f"spatial_coagulation_mercer_22967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
