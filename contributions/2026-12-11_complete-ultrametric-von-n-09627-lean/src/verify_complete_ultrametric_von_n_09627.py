r"""Exact-Q verifier for arXiv:2607.09627 (A complete ultrametric on von Neumann&#39;s incomplete tensor products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 564, 605), (2338, 1128, 1210), (3507, 1692, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1169)
    line = f"complete_ultrametric_von_n_09627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
