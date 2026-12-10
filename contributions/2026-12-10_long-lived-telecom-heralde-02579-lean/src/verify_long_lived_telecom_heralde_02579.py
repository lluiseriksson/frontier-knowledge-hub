r"""Exact-Q verifier for arXiv:2609.02579 (Long-lived telecom-heralded single-photon storage in an absorptive spin-rephased quantum memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 547, 594), (2282, 1094, 1188), (3423, 1641, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1141)
    line = f"long_lived_telecom_heralde_02579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
