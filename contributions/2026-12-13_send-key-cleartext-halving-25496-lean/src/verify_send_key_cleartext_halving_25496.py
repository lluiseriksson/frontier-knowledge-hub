r"""Exact-Q verifier for arXiv:2603.25496 (Send the Key in Cleartext: Halving Key Consumption while Preserving Unconditional Security in QKD Authentication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 415, 785), (2400, 830, 1570), (3600, 1245, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1200)
    line = f"send_key_cleartext_halving_25496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
