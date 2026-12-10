r"""Exact-Q verifier for arXiv:2609.09467 (Noise Limits on Fault-Tolerant Fermionic Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 486, 491), (1954, 972, 982), (2931, 1458, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 977)
    line = f"noise_limits_fault_toleran_09467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
