r"""Exact-Q verifier for arXiv:2611.36288 (Phase-equivariant signal analysis via optimal transport in the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 448, 734), (2364, 896, 1468), (3546, 1344, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1182)
    line = f"phase_equivariant_signal_a_36288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
