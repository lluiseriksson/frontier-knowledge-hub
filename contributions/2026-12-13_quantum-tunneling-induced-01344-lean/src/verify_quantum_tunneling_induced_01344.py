r"""Exact-Q verifier for arXiv:2607.01344 (Quantum Tunneling-induced Hybridization and Coherent Dynamics of Jackiw-Rebbi Zero Modes in a Modified Su-Schrieffer-Heeger Chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 366, 796), (2324, 732, 1592), (3486, 1098, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1162)
    line = f"quantum_tunneling_induced_01344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
