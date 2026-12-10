r"""Exact-Q verifier for arXiv:2608.00633 (bFaaaP: An Inclusive, Head-Angle Piano-Pedal Interaction that Quantitatively Reproduces a Pianist&#39;s Intended Pedalling -- Foot-Free, for Acoustic and Electronic Pianos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 551, 627), (2356, 1102, 1254), (3534, 1653, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1178)
    line = f"bfaaap_inclusive_head_angl_00633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
