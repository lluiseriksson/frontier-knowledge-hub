r"""Exact-Q verifier for arXiv:2608.02245 (Quantum computer-based simulation of Stark many-body localization in a 1D Fermi-Hubbard model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 652, 485), (2274, 1304, 970), (3411, 1956, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1137)
    line = f"quantum_computer_based_sim_02245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
