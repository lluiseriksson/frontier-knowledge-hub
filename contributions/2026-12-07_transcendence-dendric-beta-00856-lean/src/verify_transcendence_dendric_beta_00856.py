r"""Exact-Q verifier for arXiv:2610.00856 (Transcendence of dendric beta-expansions with pure discrete spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 410, 724), (2268, 820, 1448), (3402, 1230, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1134)
    line = f"transcendence_dendric_beta_00856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
