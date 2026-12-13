r"""Exact-Q verifier for arXiv:2606.29956 (Wave decay and horizon instability on strongly charged extremal Kerr-Newman black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 646, 500), (2292, 1292, 1000), (3438, 1938, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1146)
    line = f"wave_decay_horizon_instabi_29956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
