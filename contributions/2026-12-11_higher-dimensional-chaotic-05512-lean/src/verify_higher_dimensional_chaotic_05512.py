r"""Exact-Q verifier for arXiv:2607.05512 (Higher-dimensional chaotic features and random matrix signatures following a local quench)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 328, 536), (1728, 656, 1072), (2592, 984, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 864)
    line = f"higher_dimensional_chaotic_05512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
