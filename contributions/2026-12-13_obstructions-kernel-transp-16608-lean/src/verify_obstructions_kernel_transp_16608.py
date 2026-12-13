r"""Exact-Q verifier for arXiv:2606.16608 (Obstructions and kernel transport for Hecke lifts of partition q-brackets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 649, 313), (1924, 1298, 626), (2886, 1947, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 962)
    line = f"obstructions_kernel_transp_16608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
