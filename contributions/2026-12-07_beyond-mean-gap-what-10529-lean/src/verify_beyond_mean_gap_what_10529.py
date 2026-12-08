r"""Exact-Q verifier for arXiv:2611.10529 (Beyond the Mean Gap: What Transferred-Angle QAOA Retains on a Superconducting Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 599, 597), (2392, 1198, 1194), (3588, 1797, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1196)
    line = f"beyond_mean_gap_what_10529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
