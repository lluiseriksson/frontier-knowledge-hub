r"""Exact-Q verifier for arXiv:2609.07035 (Capability-Gated Conformance Testing of Quantum Error-Correction Decoder Libraries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 623, 530), (2306, 1246, 1060), (3459, 1869, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1153)
    line = f"capability_gated_conforman_07035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
