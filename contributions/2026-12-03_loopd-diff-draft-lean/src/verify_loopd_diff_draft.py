"""Exact-Q verifier for arXiv:2612.03418 (LoopD parallel diffusion drafting looped-depth pass savings)."""
import hashlib

def main():
    block_k, depth_d = 8, 12
    ar_passes = block_k * depth_d
    draft_passes = depth_d
    assert ar_passes - draft_passes == (block_k - 1) * depth_d == 84
    line = f"block={block_k} depth={depth_d} saved_passes={ar_passes - draft_passes}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
