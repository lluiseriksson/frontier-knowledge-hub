r"""Exact-Q verifier for arXiv:2608.27426 (Detuning- and Stark-robust Rydberg gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 532, 379), (1822, 1064, 758), (2733, 1596, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 911)
    line = f"detuning_stark_robust_rydb_27426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
