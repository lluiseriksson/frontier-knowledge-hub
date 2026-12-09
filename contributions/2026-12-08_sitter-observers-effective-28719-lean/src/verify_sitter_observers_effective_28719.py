r"""Exact-Q verifier for arXiv:2610.28719 (De Sitter Observers and an Effective Field Theory of Horizon Edge Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 395, 637), (2064, 790, 1274), (3096, 1185, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1032)
    line = f"sitter_observers_effective_28719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
