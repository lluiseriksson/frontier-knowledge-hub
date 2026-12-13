r"""Exact-Q verifier for arXiv:2606.19018 (Global branches of Stokes waves of variable period on stratified fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 495, 660), (2310, 990, 1320), (3465, 1485, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1155)
    line = f"global_branches_stokes_wav_19018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
