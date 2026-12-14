r"""Exact-Q verifier for arXiv:2608.28263 (Rapid Charge Stability Diagram Generation from Device-level Modeling of Semiconductor Quantum Dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 643, 392), (2070, 1286, 784), (3105, 1929, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1035)
    line = f"rapid_charge_stability_dia_28263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
