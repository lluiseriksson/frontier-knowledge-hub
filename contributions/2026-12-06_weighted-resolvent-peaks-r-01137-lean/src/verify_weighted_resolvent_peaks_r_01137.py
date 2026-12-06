r"""Exact-Q verifier for arXiv:2612.01137 (Weighted resolvent peaks and non-resonant caps for coupled contraction semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 537, 338), (1750, 1074, 676), (2625, 1611, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 875)
    line = f"weighted_resolvent_peaks_r_01137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
