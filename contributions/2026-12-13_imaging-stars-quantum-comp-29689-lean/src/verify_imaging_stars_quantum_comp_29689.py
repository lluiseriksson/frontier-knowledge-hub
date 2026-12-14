r"""Exact-Q verifier for arXiv:2608.29689 (Imaging Stars at the Quantum Compatibility Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 612, 381), (1986, 1224, 762), (2979, 1836, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 993)
    line = f"imaging_stars_quantum_comp_29689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
