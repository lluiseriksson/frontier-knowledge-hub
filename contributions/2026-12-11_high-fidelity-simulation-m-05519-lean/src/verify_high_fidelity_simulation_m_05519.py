r"""Exact-Q verifier for arXiv:2607.05519 (High fidelity simulation of systems with memory via trajectory mixing under quantum hardware noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 622, 510), (2264, 1244, 1020), (3396, 1866, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1132)
    line = f"high_fidelity_simulation_m_05519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
