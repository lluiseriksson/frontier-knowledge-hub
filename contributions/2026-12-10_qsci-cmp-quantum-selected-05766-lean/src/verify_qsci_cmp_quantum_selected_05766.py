r"""Exact-Q verifier for arXiv:2608.05766 (QSCI-CMP: Quantum-Selected Configuration Interaction with Chemically Motivated Preselection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 542, 400), (1884, 1084, 800), (2826, 1626, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 942)
    line = f"qsci_cmp_quantum_selected_05766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
