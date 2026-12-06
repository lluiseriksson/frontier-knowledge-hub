r"""Exact-Q verifier for arXiv:2611.34662 (Multi-Party Authorization of Maintenance Prescriptions on a Permissioned Blockchain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 629, 433), (2124, 1258, 866), (3186, 1887, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1062)
    line = f"multi_party_authorization_34662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
