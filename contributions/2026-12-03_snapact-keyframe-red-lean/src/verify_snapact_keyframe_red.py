"""Exact-Q verifier for arXiv:2612.03522 (SnapAct selective visual-action keyframe memory reduction)."""
import hashlib

def main():
    horizon, snaps, tok_per_snap = 180, 12, 64
    assert snaps <= horizon
    saved = (horizon - snaps) * tok_per_snap
    assert horizon * tok_per_snap - snaps * tok_per_snap == saved == 10752
    line = f"horizon={horizon} snaps={snaps} saved_tokens={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
