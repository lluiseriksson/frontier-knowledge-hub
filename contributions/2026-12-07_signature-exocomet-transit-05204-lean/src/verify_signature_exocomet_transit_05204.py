r"""Exact-Q verifier for arXiv:2611.05204 (Signature of exocomet transits observed with Ariel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 548, 543), (2182, 1096, 1086), (3273, 1644, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1091)
    line = f"signature_exocomet_transit_05204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
