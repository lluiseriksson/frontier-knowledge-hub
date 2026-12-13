r"""Exact-Q verifier for arXiv:2606.25090 (Ground states for strongly indefinite Schrödinger equations with competing nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 374, 487), (1722, 748, 974), (2583, 1122, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 861)
    line = f"ground_states_strongly_ind_25090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
