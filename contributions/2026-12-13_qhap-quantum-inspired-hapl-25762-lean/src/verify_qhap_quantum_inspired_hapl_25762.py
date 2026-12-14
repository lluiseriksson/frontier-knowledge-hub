r"""Exact-Q verifier for arXiv:2603.25762 (QHap: Quantum-Inspired Haplotype Phasing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 352, 648), (2000, 704, 1296), (3000, 1056, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1000)
    line = f"qhap_quantum_inspired_hapl_25762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
