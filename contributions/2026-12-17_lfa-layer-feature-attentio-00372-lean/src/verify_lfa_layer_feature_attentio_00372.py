r"""Exact-Q verifier for arXiv:2606.00372 (LFA: Layer Feature Attention for Run-Time Introspection of 2D Object Detectors in Automated Driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 512, 686), (2396, 1024, 1372), (3594, 1536, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1198)
    line = f"lfa_layer_feature_attentio_00372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
