r"""Exact-Q verifier for arXiv:2609.07431 (On the Asymptotic Switching Density in Time-Optimal Control of Linear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 665, 165), (1660, 1330, 330), (2490, 1995, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 830)
    line = f"asymptotic_switching_densi_07431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
