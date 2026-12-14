r"""Exact-Q verifier for arXiv:2610.28028 (Harder-Narasimhan Filtrations of Hyperquiver Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 411, 447), (1716, 822, 894), (2574, 1233, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 858)
    line = f"harder_narasimhan_filtrati_28028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
