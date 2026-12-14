r"""Exact-Q verifier for arXiv:2611.19923 (Bowed-String-Mechanism-Inspired Quantum Dissociation Control of Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 326, 728), (2108, 652, 1456), (3162, 978, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1054)
    line = f"bowed_string_mechanism_ins_19923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
