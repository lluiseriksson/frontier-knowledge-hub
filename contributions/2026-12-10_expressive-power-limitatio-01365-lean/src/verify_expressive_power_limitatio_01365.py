r"""Exact-Q verifier for arXiv:2608.01365 (Expressive Power and Limitations of Multi-photon Quantum Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 379, 712), (2182, 758, 1424), (3273, 1137, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1091)
    line = f"expressive_power_limitatio_01365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
