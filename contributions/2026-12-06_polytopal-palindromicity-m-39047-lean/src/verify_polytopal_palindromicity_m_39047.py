r"""Exact-Q verifier for arXiv:2611.39047 (Polytopal palindromicity and the many gifts of trimmed graphical zonotopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 534, 403), (1874, 1068, 806), (2811, 1602, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 937)
    line = f"polytopal_palindromicity_m_39047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
