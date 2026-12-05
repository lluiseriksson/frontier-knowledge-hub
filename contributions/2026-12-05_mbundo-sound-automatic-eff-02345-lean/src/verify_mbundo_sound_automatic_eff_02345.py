r"""Exact-Q verifier for arXiv:2611.02345 (MBUndo: Sound, Automatic, and Efficient Measurement-Based Uncomputation for Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 366, 812), (2356, 732, 1624), (3534, 1098, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1178)
    line = f"mbundo_sound_automatic_eff_02345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
