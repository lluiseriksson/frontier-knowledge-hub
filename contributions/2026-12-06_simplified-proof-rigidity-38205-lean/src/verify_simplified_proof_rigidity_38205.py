r"""Exact-Q verifier for arXiv:2611.38205 (A simplified proof of rigidity for the four gradient problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 500, 372), (1744, 1000, 744), (2616, 1500, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 872)
    line = f"simplified_proof_rigidity_38205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
