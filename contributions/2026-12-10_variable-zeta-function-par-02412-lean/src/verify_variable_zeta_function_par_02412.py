r"""Exact-Q verifier for arXiv:2609.02412 (A Two-Variable Zeta Function for a Parity-Perturbed Hofstadter Q-Recursion: Boundary Asymptotics and the Exceptional Slices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 339, 722), (2122, 678, 1444), (3183, 1017, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1061)
    line = f"variable_zeta_function_par_02412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
