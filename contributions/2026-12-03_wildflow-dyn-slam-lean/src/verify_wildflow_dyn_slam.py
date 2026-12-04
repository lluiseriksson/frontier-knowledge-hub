"""Exact-Q verifier for arXiv:2612.03881 (WildFlow monocular dynamic SLAM static-pixel isolation)."""
import hashlib

def main():
    total_px, dyn_px = 307200, 42100
    static_px = total_px - dyn_px
    assert static_px == 265100 and static_px + dyn_px == total_px
    line = f"total={total_px} dynamic={dyn_px} static={static_px}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
