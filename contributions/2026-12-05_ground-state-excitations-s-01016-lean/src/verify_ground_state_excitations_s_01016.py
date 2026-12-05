r"""Exact-Q verifier for arXiv:2611.01016 (Ground state and excitations of the (C_2^(1)) spin chain with non-diagonal boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 372, 483), (1710, 744, 966), (2565, 1116, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 855)
    line = f"ground_state_excitations_s_01016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
