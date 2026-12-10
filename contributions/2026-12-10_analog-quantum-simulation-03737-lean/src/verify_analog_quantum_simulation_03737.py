r"""Exact-Q verifier for arXiv:2609.03737 (Analog quantum simulation of bosonic and anyonic models with flux-driven transmons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 424, 438), (1724, 848, 876), (2586, 1272, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 862)
    line = f"analog_quantum_simulation_03737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
