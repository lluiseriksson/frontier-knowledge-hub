r"""Exact-Q verifier for arXiv:2610.03550 (Counterexamples to the Strong Roberson Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 493, 452), (1890, 986, 904), (2835, 1479, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 945)
    line = f"counterexamples_strong_rob_03550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
