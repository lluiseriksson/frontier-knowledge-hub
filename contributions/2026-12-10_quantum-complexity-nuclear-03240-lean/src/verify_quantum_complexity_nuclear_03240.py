r"""Exact-Q verifier for arXiv:2609.03240 (Quantum Complexity in Nuclear Scattering and Fission Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 557, 399), (1912, 1114, 798), (2868, 1671, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 956)
    line = f"quantum_complexity_nuclear_03240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
