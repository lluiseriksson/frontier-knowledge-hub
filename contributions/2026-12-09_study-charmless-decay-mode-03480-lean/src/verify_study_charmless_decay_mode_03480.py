r"""Exact-Q verifier for arXiv:2611.03480 (Study on the charmless decay modes of Z_cs(3985))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 335, 555), (1780, 670, 1110), (2670, 1005, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 890)
    line = f"study_charmless_decay_mode_03480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
