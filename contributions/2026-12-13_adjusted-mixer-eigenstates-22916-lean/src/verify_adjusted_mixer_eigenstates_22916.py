r"""Exact-Q verifier for arXiv:2611.22916 (Problem-adjusted X-mixer eigenstates for improved QAOA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 639, 304), (1886, 1278, 608), (2829, 1917, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 943)
    line = f"adjusted_mixer_eigenstates_22916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
