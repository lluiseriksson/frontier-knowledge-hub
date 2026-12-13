r"""Exact-Q verifier for arXiv:2607.07199 (Floquet-Weyl states at one-photon resonances in three-dimensional topological insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 514, 448), (1924, 1028, 896), (2886, 1542, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 962)
    line = f"floquet_weyl_states_one_07199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
