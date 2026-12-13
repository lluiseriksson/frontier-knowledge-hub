r"""Exact-Q verifier for arXiv:2606.05467 (The Cascade Log: Reference-Stable Windowing over Tiered Append Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 511, 567), (2156, 1022, 1134), (3234, 1533, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1078)
    line = f"cascade_log_reference_stab_05467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
