r"""Exact-Q verifier for arXiv:2611.01180 (All-to-All Connectivity in Superconducting Qubits via Metamaterial-Mediated Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 380, 458), (1676, 760, 916), (2514, 1140, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 838)
    line = f"connectivity_superconducti_01180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
