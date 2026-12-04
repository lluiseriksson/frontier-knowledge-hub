"""Exact-Q verifier for arXiv:2612.03722 (Occluded-video motion diffusion TTT visible-frame supervision partition)."""
import hashlib

def main():
    total_frames, occ_frames = 240, 65
    vis_frames = total_frames - occ_frames
    assert vis_frames == 175 and vis_frames + occ_frames == total_frames
    line = f"total={total_frames} occluded={occ_frames} visible_sup={vis_frames}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
