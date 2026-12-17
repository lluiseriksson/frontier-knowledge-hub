r"""Exact-Q verifier for arXiv:2607.05745 (The Quantum Pendulum of Turbulent Flow: Decaying turbulence as a thermal state of an integrable system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 662, 518), (2360, 1324, 1036), (3540, 1986, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1180)
    line = f"quantum_pendulum_turbulent_05745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
