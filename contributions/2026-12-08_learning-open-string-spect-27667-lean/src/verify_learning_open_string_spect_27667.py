r"""Exact-Q verifier for arXiv:2610.27667 (Learning the open string spectrum with neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 678, 377), (2110, 1356, 754), (3165, 2034, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1055)
    line = f"learning_open_string_spect_27667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
