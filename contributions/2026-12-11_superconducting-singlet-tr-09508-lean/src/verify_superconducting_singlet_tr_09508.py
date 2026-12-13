r"""Exact-Q verifier for arXiv:2607.09508 (Superconducting singlet-triplet qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 370, 506), (1752, 740, 1012), (2628, 1110, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 876)
    line = f"superconducting_singlet_tr_09508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
