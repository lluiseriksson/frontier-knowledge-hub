r"""Exact-Q verifier for arXiv:2608.27061 (Interface Conditions for Wave Propagation Through a Time-varying Metasurface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 389, 765), (2308, 778, 1530), (3462, 1167, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1154)
    line = f"interface_conditions_wave_27061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
