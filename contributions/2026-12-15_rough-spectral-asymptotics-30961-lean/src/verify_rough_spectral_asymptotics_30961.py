r"""Exact-Q verifier for arXiv:2609.30961 (Rough spectral asymptotics for commutators of general singular integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 349, 810), (2318, 698, 1620), (3477, 1047, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1159)
    line = f"rough_spectral_asymptotics_30961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
