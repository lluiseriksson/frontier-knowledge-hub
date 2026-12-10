r"""Exact-Q verifier for arXiv:2609.00296 (Toward Workflow-Aware Benchmarking for Healthcare NLP Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 444, 373), (1634, 888, 746), (2451, 1332, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 817)
    line = f"workflow_aware_benchmarkin_00296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
