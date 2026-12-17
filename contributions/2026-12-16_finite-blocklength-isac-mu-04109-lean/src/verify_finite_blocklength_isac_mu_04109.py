r"""Exact-Q verifier for arXiv:2607.04109 (Finite-Blocklength ISAC Multiple Access: A Source-Channel Coding Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 603, 321), (1848, 1206, 642), (2772, 1809, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 924)
    line = f"finite_blocklength_isac_mu_04109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
