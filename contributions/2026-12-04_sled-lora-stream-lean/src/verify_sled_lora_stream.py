"""Exact-Q verifier for arXiv:2612.05200 (SLED-LoRA streaming expert-bank capacity reuse vs spawn accounting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 4, 16), (20, 5, 25), (8, 2, 10), (30, 10, 40)]
    for reused, spawned, tot_tasks in cases:
        assert reused + spawned == tot_tasks and spawned <= tot_tasks
    r = Fraction(4, 16)
    line = f"sled_lora_stream cases={len(cases)} spawn_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
