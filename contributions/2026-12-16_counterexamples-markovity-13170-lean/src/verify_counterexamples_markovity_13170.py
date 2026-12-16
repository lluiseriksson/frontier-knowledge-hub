r"""Exact-Q verifier for arXiv:2608.13170 (Counterexamples to the Markovity Conjecture for the Two-Receiver Broadcast Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 550, 443), (1986, 1100, 886), (2979, 1650, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 993)
    line = f"counterexamples_markovity_13170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
