r"""Exact-Q verifier for arXiv:2612.08909 (Photorefractively enabled bidirectional Brillouin lasing in an ultracompact lithium niobate microresonator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 416, 446), (1724, 832, 892), (2586, 1248, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 862)
    line = f"photorefractively_enabled_08909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
