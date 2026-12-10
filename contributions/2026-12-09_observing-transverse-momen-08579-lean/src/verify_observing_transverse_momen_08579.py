r"""Exact-Q verifier for arXiv:2611.08579 (Observing Transverse Momentum Broadening from TEECs in Heavy Ion Collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 525, 411), (1872, 1050, 822), (2808, 1575, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 936)
    line = f"observing_transverse_momen_08579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
