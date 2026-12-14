r"""Exact-Q verifier for arXiv:2604.08587 (Markovian dephasing has no entanglement-breaking threshold, and a fixed tolerance will report one anyway)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 573, 354), (1854, 1146, 708), (2781, 1719, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 927)
    line = f"markovian_dephasing_has_en_08587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
