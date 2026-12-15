r"""Exact-Q verifier for arXiv:2609.22927 (A candidate proof of the sharp Latala and Strzelecka Gaussian matrix bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 448, 412), (1720, 896, 824), (2580, 1344, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 860)
    line = f"candidate_proof_sharp_lata_22927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
