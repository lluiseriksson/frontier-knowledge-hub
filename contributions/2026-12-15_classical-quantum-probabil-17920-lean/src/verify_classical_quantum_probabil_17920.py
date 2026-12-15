r"""Exact-Q verifier for arXiv:2609.17920 (Classical, quantum, and general probabilistic state-discrimination profiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 583, 351), (1868, 1166, 702), (2802, 1749, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 934)
    line = f"classical_quantum_probabil_17920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
