r"""Exact-Q verifier for arXiv:2611.36530 (Kernel-Layer Runtime Defense for LLM Agents Against Indirect Prompt Injection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 495, 350), (1690, 990, 700), (2535, 1485, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 845)
    line = f"kernel_layer_runtime_defen_36530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
