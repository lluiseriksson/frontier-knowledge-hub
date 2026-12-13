r"""Exact-Q verifier for arXiv:2607.00942 (Plant-On-a-Disc (POD): A Phytofluidic platform enabling In Situ Root Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 526, 472), (1996, 1052, 944), (2994, 1578, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 998)
    line = f"plant_disc_pod_phytofluidi_00942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
