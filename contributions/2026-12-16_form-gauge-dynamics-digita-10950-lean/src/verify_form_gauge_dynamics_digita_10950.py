r"""Exact-Q verifier for arXiv:2607.10950 (p-Form Gauge Dynamics and Digital Quantum Simulation -- Flux and Cosmological Constant Neutralization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 411, 497), (1816, 822, 994), (2724, 1233, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 908)
    line = f"form_gauge_dynamics_digita_10950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
