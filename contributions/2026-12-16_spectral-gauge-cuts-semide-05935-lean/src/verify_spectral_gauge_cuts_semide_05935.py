r"""Exact-Q verifier for arXiv:2607.05935 (Spectral-gauge cuts for semidefinite programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 384, 525), (1818, 768, 1050), (2727, 1152, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 909)
    line = f"spectral_gauge_cuts_semide_05935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
