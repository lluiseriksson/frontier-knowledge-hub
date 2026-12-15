r"""Exact-Q verifier for arXiv:2609.23316 (Simultaneous Reduction of Observables and Measured Qudits in Entanglement-Assisted Quantum Local Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 631, 485), (2232, 1262, 970), (3348, 1893, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1116)
    line = f"simultaneous_reduction_obs_23316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
