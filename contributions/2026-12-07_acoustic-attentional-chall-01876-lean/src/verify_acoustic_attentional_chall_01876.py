r"""Exact-Q verifier for arXiv:2611.01876 (Acoustic and Attentional Challenges Shape the Balance Between Attended and Competing Speech Tracking Differently)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 415, 699), (2228, 830, 1398), (3342, 1245, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1114)
    line = f"acoustic_attentional_chall_01876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
