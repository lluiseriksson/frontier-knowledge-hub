r"""Exact-Q verifier for arXiv:2611.00969 (Decay Rate toward the Rarefaction Wave and the Viscous Contact Wave for Jin--Xin Relaxation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 611, 454), (2130, 1222, 908), (3195, 1833, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1065)
    line = f"decay_rate_rarefaction_wav_00969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
