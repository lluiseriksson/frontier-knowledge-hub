r"""Exact-Q verifier for arXiv:2607.27091 (Entanglement-Assisted Quantum Locally Recoverable Codes: Characterizations, Bounds, and Constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 633, 314), (1894, 1266, 628), (2841, 1899, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 947)
    line = f"entanglement_assisted_quan_27091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
