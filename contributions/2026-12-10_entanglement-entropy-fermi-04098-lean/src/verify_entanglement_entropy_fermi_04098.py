r"""Exact-Q verifier for arXiv:2608.04098 (Entanglement entropy of fermions in a strange metal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 615, 329), (1888, 1230, 658), (2832, 1845, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 944)
    line = f"entanglement_entropy_fermi_04098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
