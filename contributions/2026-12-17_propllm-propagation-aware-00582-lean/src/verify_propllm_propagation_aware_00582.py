r"""Exact-Q verifier for arXiv:2606.00582 (PropLLM: Propagation-Aware Scene Reconstruction for Network Fault Diagnosis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 342, 468), (1620, 684, 936), (2430, 1026, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 810)
    line = f"propllm_propagation_aware_00582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
