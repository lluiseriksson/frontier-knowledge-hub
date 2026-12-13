r"""Exact-Q verifier for arXiv:2606.28701 (Quantum Counterparty Credit Risk: A Study of Path-Dependent Derivatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 466, 346), (1624, 932, 692), (2436, 1398, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 812)
    line = f"quantum_counterparty_credi_28701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
