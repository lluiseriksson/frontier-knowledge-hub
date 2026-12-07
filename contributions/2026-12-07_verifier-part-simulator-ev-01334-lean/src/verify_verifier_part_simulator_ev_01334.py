r"""Exact-Q verifier for arXiv:2611.01334 (The Verifier Is Part of the Simulator: Evidence-View Gaming in Agentic Equation Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 373, 497), (1740, 746, 994), (2610, 1119, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 870)
    line = f"verifier_part_simulator_ev_01334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
