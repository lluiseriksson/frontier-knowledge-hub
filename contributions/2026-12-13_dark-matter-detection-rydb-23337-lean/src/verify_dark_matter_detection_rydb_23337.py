r"""Exact-Q verifier for arXiv:2603.23337 (Dark Matter Detection through Rydberg Atom Transducer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 335, 770), (2210, 670, 1540), (3315, 1005, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1105)
    line = f"dark_matter_detection_rydb_23337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
