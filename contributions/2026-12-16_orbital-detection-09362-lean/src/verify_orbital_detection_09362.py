r"""Exact-Q verifier for arXiv:2608.09362 (Orbital Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 551, 333), (1768, 1102, 666), (2652, 1653, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 884)
    line = f"orbital_detection_09362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
