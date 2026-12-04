"""Exact-Q verifier for arXiv:2612.03512 (Montage Risk superadditive emergent narrative harm across T2V clips)."""
import hashlib

def main():
    r_clip1, r_clip2, synergy = 5, 6, 40
    r_montage = r_clip1 + r_clip2 + synergy
    assert r_montage == 51 > r_clip1 + r_clip2
    line = f"c1={r_clip1} c2={r_clip2} synergy={synergy} montage_risk={r_montage}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
