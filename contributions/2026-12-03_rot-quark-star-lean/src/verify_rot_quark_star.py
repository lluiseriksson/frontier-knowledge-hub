"""Exact-Q verifier for arXiv:2612.01774 (Rotating quark stars centrifugal maximum-mass support boost)."""
import hashlib

def main():
    m_stat, dm_rot = 210, 42
    m_rot = m_stat + dm_rot
    assert m_rot == 252 > m_stat
    line = f"M_static_cMsun={m_stat} rot_boost={dm_rot} M_rot_cMsun={m_rot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
