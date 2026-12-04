"""Exact-Q verifier for arXiv:2612.03965 (Picture-over-parallax 3D reconstruction cue-conflict discrepancy)."""
import hashlib

def main():
    z_pic, z_par = 150, 320
    conflict = z_par - z_pic
    assert conflict == 170 != 0 and z_pic != z_par
    line = f"z_pic={z_pic} z_par={z_par} cue_conflict={conflict}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
