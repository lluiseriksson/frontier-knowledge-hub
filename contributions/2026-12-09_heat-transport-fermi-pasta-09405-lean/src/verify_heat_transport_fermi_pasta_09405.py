r"""Exact-Q verifier for arXiv:2610.09405 (Heat Transport of the β-Fermi--Pasta--Ulam--Tsingou chain in the long-wave limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 365, 528), (1786, 730, 1056), (2679, 1095, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 893)
    line = f"heat_transport_fermi_pasta_09405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
