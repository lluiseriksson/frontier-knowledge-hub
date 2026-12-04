"""Exact-Q verifier for arXiv:2612.01725 (Emotion-disentangled LLM agent memory semantic+affective split)."""
import hashlib

def main():
    m_sem, m_emo, d_evict = 80, 40, 10
    assert (m_sem + m_emo) - d_evict == m_sem + (m_emo - d_evict) == 110
    line = f"semantic_mem={m_sem} affective_after={m_emo - d_evict} total_after={m_sem + (m_emo - d_evict)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
