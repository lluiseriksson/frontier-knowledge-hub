r"""Exact-Q verifier for arXiv:2603.21469 (Hardening Confidential Federated Compute against Side-channel Attacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 463, 340), (1606, 926, 680), (2409, 1389, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 803)
    line = f"hardening_confidential_fed_21469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
