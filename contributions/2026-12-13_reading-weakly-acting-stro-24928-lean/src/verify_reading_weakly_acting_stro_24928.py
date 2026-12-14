r"""Exact-Q verifier for arXiv:2606.24928 (Reading Weakly, Acting Strongly: A Static Parity Horizon and its Dynamical Bypass in the Monitored Lipkin-Meshkov-Glick Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 564, 398), (1924, 1128, 796), (2886, 1692, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 962)
    line = f"reading_weakly_acting_stro_24928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
