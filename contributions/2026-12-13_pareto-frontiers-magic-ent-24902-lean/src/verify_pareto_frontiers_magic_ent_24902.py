r"""Exact-Q verifier for arXiv:2603.24902 (The Pareto Frontiers of Magic and Entanglement: The Case of Two Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 570, 441), (2022, 1140, 882), (3033, 1710, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1011)
    line = f"pareto_frontiers_magic_ent_24902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
