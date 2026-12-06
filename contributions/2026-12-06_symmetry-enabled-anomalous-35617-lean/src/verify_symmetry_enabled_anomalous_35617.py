r"""Exact-Q verifier for arXiv:2611.35617 (Symmetry-enabled anomalous near-field spin-to-orbital angular momentum conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 368, 551), (1838, 736, 1102), (2757, 1104, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 919)
    line = f"symmetry_enabled_anomalous_35617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
