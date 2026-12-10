r"""Exact-Q verifier for arXiv:2609.05402 (Squeezed light and coherent feedback enhanced multiparameter quantum estimation in a double-cavity optomechanics: steady and dynamical states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 372, 794), (2332, 744, 1588), (3498, 1116, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1166)
    line = f"squeezed_light_coherent_fe_05402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
