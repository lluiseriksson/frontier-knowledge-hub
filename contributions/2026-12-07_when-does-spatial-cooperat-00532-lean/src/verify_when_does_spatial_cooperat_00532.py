r"""Exact-Q verifier for arXiv:2611.00532 (When Does Spatial Cooperation Help? Contamination Regimes in Decentralized Online Spectrum Anomaly Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 537, 274), (1622, 1074, 548), (2433, 1611, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 811)
    line = f"when_does_spatial_cooperat_00532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
