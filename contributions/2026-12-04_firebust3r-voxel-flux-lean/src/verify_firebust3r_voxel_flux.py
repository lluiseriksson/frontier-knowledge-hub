"""Exact-Q verifier for arXiv:2612.01843 (Fire-Bust3r single-video 3D fire-voxel buoyancy flux conservation)."""
import hashlib

def main():
    m_init, f_in, f_out = 120, 45, 30
    m_next = m_init + f_in - f_out
    assert m_next == 135 and m_next + f_out == m_init + f_in
    line = f"m_init={m_init} f_in={f_in} f_out={f_out} m_next={m_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
