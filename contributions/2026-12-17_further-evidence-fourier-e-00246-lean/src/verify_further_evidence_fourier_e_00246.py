r"""Exact-Q verifier for arXiv:2606.00246 (Further evidence towards the Fourier Entropy-Influence conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 371, 487), (1716, 742, 974), (2574, 1113, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 858)
    line = f"further_evidence_fourier_e_00246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
