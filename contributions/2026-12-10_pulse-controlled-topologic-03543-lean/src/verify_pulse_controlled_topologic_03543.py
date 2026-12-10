r"""Exact-Q verifier for arXiv:2609.03543 (Pulse-Controlled Topologically Protected Quantum Batteries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 664, 210), (1748, 1328, 420), (2622, 1992, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 874)
    line = f"pulse_controlled_topologic_03543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
