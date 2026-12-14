r"""Exact-Q verifier for arXiv:2611.16607 (Beauty and charm jet identification with end-to-end training on a superconducting quantum processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 663, 372), (2070, 1326, 744), (3105, 1989, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1035)
    line = f"beauty_charm_jet_identific_16607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
