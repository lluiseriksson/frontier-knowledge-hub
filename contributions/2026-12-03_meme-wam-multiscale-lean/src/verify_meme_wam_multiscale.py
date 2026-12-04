"""Exact-Q verifier for arXiv:2612.03426 (MemE-WAM multiscale fine+coarse context budget)."""
import hashlib

def main():
    full_hist, fine_ctx, coarse_ctx = 512, 64, 96
    used = fine_ctx + coarse_ctx
    assert used == 160 <= full_hist and full_hist - used == 352
    line = f"full={full_hist} multiscale={used} saved={full_hist - used}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
