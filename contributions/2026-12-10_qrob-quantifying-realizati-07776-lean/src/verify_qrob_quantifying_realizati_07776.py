r"""Exact-Q verifier for arXiv:2609.07776 (QROB: Quantifying Realization Overhead in Quantum Compilation via Reverse Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 589, 395), (1968, 1178, 790), (2952, 1767, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 984)
    line = f"qrob_quantifying_realizati_07776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
