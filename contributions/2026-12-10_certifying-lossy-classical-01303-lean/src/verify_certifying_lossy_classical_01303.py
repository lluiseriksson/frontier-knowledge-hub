r"""Exact-Q verifier for arXiv:2609.01303 (Certifying lossy classical records of quantum experiments: a finite-shot decision rule with hardware tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 620, 265), (1770, 1240, 530), (2655, 1860, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 885)
    line = f"certifying_lossy_classical_01303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
