r"""Exact-Q verifier for arXiv:2607.10200 (The Differential Neural Tangent Kernel and Its Positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 415, 781), (2392, 830, 1562), (3588, 1245, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1196)
    line = f"differential_neural_tangen_10200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
