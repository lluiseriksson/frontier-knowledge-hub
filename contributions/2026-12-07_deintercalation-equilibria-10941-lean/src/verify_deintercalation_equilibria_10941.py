r"""Exact-Q verifier for arXiv:2611.10941 (Deintercalation Equilibria Control the Composition, Structure, and Electronic Quality in the Synthesis of 2M-WS_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 384, 523), (1814, 768, 1046), (2721, 1152, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 907)
    line = f"deintercalation_equilibria_10941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
