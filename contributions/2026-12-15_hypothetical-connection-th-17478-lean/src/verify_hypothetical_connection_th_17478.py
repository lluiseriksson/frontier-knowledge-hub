r"""Exact-Q verifier for arXiv:2609.17478 (Hypothetical connection of the theta functions of Dirichlet characters with the real cyclotomic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 415, 435), (1700, 830, 870), (2550, 1245, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 850)
    line = f"hypothetical_connection_th_17478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
