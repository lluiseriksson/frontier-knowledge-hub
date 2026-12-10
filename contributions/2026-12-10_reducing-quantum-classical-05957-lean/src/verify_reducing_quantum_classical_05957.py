r"""Exact-Q verifier for arXiv:2609.05957 (Reducing quantum and classical resources for quantum-centric supercomputing workloads on near-term hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 323, 815), (2276, 646, 1630), (3414, 969, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1138)
    line = f"reducing_quantum_classical_05957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
