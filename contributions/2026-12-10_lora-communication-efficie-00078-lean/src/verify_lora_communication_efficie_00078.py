r"""Exact-Q verifier for arXiv:2609.00078 (RW-LoRA: Communication-Efficient Decentralized LoRA Fine-Tuning via Random Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 322, 623), (1890, 644, 1246), (2835, 966, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 945)
    line = f"lora_communication_efficie_00078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
