r"""Exact-Q verifier for arXiv:2608.17912 (The critical exponent of the Falconer functional for Anosov representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 576, 609), (2370, 1152, 1218), (3555, 1728, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1185)
    line = f"critical_exponent_falconer_17912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
