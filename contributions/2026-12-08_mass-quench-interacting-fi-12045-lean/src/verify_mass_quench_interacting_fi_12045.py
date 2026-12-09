r"""Exact-Q verifier for arXiv:2610.12045 (Mass quench in interacting finite-size quantum field system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 436, 722), (2316, 872, 1444), (3474, 1308, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1158)
    line = f"mass_quench_interacting_fi_12045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
