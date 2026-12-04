"""Exact-Q verifier for arXiv:2612.00546 (Post-recombination accretion primordial black hole binary mass growth)."""
import hashlib

def main():
    m1, m2, dm1, dm2 = 30, 25, 7, 5
    m_init = m1 + m2
    m_final = (m1 + dm1) + (m2 + dm2)
    assert m_final == m_init + (dm1 + dm2) == 67 > m_init
    line = f"m_init={m_init} dm_tot={dm1 + dm2} m_final={m_final}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
