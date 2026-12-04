"""Exact-Q verifier for arXiv:2612.01112 (VisionCreator-S1 Skill-GRPO zero-sum centered group advantage)."""
import hashlib

def main():
    r = [10, 14, 18, 22]
    n = len(r)
    s = sum(r)
    centered = [n * ri - s for ri in r]
    assert sum(centered) == 0 and centered == [-24, -8, 8, 24]
    line = f"group_sum={s} centered_sum={sum(centered)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
