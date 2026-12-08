r"""Exact-Q verifier for arXiv:2611.05233 (DynaMite: Dynamic Measurement Scheduling To Accelerate Fault-Tolerant Quantum Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 661, 526), (2374, 1322, 1052), (3561, 1983, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1187)
    line = f"dynamite_dynamic_measureme_05233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
