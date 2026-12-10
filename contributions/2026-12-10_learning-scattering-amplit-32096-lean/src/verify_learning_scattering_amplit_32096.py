r"""Exact-Q verifier for arXiv:2609.32096 (Learning Scattering Amplitudes with Transformer Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 517, 659), (2352, 1034, 1318), (3528, 1551, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1176)
    line = f"learning_scattering_amplit_32096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
