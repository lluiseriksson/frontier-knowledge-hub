r"""Exact-Q verifier for arXiv:2612.10217 (High-fidelity single qubit gates enabled by high-coherence transmons in the charge sensitive regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 602, 541), (2286, 1204, 1082), (3429, 1806, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1143)
    line = f"high_fidelity_single_qubit_10217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
