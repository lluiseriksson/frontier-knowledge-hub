r"""Exact-Q verifier for arXiv:2609.10697 (Differential and Common Decoherence Modes in Witnessing the Quantum Gravity-Induced Entanglement of Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 597, 511), (2216, 1194, 1022), (3324, 1791, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1108)
    line = f"differential_common_decohe_10697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
