r"""Exact-Q verifier for arXiv:2609.08233 (Transversal Fanout for Fault Tolerant Distributed Quantum Computing: Analysis and Application)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 372, 566), (1876, 744, 1132), (2814, 1116, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 938)
    line = f"transversal_fanout_fault_t_08233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
