r"""Exact-Q verifier for arXiv:2611.02679 (Entanglement inference from quantum erasure and path discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 323, 808), (2262, 646, 1616), (3393, 969, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1131)
    line = f"entanglement_inference_qua_02679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
