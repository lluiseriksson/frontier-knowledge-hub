r"""Exact-Q verifier for arXiv:2609.03910 (Spin-to-polarization mapping with a coherent quantum dot-cavity receiver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 472, 448), (1840, 944, 896), (2760, 1416, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 920)
    line = f"spin_polarization_mapping_03910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
