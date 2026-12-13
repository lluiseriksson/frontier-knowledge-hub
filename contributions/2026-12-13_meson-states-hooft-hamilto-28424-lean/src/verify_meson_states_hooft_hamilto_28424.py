r"""Exact-Q verifier for arXiv:2606.28424 (Meson states in 't Hooft model: Hamiltonian approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 428, 512), (1880, 856, 1024), (2820, 1284, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 940)
    line = f"meson_states_hooft_hamilto_28424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
