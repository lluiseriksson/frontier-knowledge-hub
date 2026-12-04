"""Exact-Q verifier for arXiv:2612.03138 (Lightweight NR-VQA trainable-range clamping soundness)."""
import hashlib

def clamp(lo: int, hi: int, y: int) -> int:
    return lo if y < lo else (hi if y > hi else y)

def main():
    lo, hi = 1, 5
    for y in range(-3, 9):
        c = clamp(lo, hi, y)
        assert lo <= c <= hi
        if lo <= y <= hi:
            assert c == y
    line = f"range=[{lo},{hi}] clamp(-2)={clamp(lo,hi,-2)} clamp(3)={clamp(lo,hi,3)} clamp(8)={clamp(lo,hi,8)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
