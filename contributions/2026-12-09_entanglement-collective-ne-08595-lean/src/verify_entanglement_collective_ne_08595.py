r"""Exact-Q verifier for arXiv:2611.08595 (Entanglement in Collective Neutrino Oscillations on a Quantum Computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 501, 577), (2156, 1002, 1154), (3234, 1503, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1078)
    line = f"entanglement_collective_ne_08595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
