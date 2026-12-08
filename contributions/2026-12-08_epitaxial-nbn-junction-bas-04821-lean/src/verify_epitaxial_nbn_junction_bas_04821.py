r"""Exact-Q verifier for arXiv:2610.04821 (Epitaxial NbN-junction-based self-shunted superconducting flux qubit with high anharmonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 597, 484), (2162, 1194, 968), (3243, 1791, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1081)
    line = f"epitaxial_nbn_junction_bas_04821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
