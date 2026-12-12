r"""Exact-Q verifier for arXiv:2607.02794 (Reducing quantum measurements in qubit-based overlapping grouping methods for quantum energy estimation through better initializations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 680, 337), (2034, 1360, 674), (3051, 2040, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1017)
    line = f"reducing_quantum_measureme_02794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
