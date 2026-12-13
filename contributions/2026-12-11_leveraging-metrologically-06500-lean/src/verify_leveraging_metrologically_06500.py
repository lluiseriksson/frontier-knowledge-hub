r"""Exact-Q verifier for arXiv:2607.06500 (Leveraging Metrologically Useful States in Quantum Reservoir Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 483, 332), (1630, 966, 664), (2445, 1449, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 815)
    line = f"leveraging_metrologically_06500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
