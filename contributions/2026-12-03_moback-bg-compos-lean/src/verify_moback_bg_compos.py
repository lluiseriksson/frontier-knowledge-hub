"""Exact-Q verifier for arXiv:2612.03507 (MoBack alpha-matte foreground-background convex pixel conservation)."""
import hashlib

def main():
    S, fg, bg = 255, 200, 40
    assert 255 * fg + (S - 255) * bg == S * fg
    assert 0 * fg + (S - 0) * bg == S * bg
    mid = 128 * fg + (S - 128) * bg
    assert S * bg <= mid <= S * fg
    line = f"S={S} fg={fg} bg={bg} mid_blend={mid}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
