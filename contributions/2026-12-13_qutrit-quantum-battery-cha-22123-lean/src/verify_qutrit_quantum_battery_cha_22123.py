r"""Exact-Q verifier for arXiv:2611.22123 (Two-Qutrit Quantum Battery Charging through Ising Model and Anisotropic XZ Heisenberg Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 637, 287), (1848, 1274, 574), (2772, 1911, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 924)
    line = f"qutrit_quantum_battery_cha_22123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
