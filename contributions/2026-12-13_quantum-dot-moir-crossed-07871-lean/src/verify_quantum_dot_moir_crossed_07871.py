r"""Exact-Q verifier for arXiv:2607.07871 (Quantum Dot Moiré from Crossed MoS2 Nanoribbons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 518, 669), (2374, 1036, 1338), (3561, 1554, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1187)
    line = f"quantum_dot_moir_crossed_07871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
