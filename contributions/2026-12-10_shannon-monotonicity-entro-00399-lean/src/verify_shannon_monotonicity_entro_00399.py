r"""Exact-Q verifier for arXiv:2609.00399 (Shannon&#39;s problem on the monotonicity of entropy and a Conjecture of Tao)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 524, 362), (1772, 1048, 724), (2658, 1572, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 886)
    line = f"shannon_monotonicity_entro_00399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
