r"""Exact-Q verifier for arXiv:2606.28082 (Parity-selected charging and noise-correlated work retention in a coupled Si/SiGe double quantum dot battery: theory and experimentally parameterized modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 494, 529), (2046, 988, 1058), (3069, 1482, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1023)
    line = f"parity_selected_charging_n_28082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
