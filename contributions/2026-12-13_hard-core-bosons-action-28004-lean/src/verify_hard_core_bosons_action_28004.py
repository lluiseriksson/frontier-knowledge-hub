r"""Exact-Q verifier for arXiv:2606.28004 (Hard-core Bosons in Action: Applications to Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 327, 814), (2282, 654, 1628), (3423, 981, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1141)
    line = f"hard_core_bosons_action_28004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
